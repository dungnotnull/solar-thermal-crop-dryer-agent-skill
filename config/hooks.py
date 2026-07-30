"""
hooks.py — Lifecycle Management & Event System
Production-grade hooks framework for skill lifecycle events, state synchronization,
and emission management for the solar-thermal-crop-dryer skill.

This module implements:
- Lifecycle hooks for skill execution phases
- Event emission and subscription system
- State synchronization primitives
- Graceful shutdown and cleanup
- Performance monitoring hooks
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Callable, Any, Dict, Optional, Awaitable
from pathlib import Path
from datetime import datetime
import time
import threading
from contextlib import contextmanager


class LifecycleEvent(str, Enum):
    """Lifecycle events for skill execution."""
    SKILL_INVOKED = "skill_invoked"
    PRE_FLIGHT = "pre_flight"
    SUB_SKILL_START = "sub_skill_start"
    SUB_SKILL_COMPLETE = "sub_skill_complete"
    SUB_SKILL_ERROR = "sub_skill_error"
    QUALITY_GATE_CHECK = "quality_gate_check"
    QUALITY_GATE_PASS = "quality_gate_pass"
    QUALITY_GATE_FAIL = "quality_gate_fail"
    AUTO_FIX_ATTEMPT = "auto_fix_attempt"
    DEGRADATION_CHANGE = "degradation_change"
    KNOWLEDGE_QUERY = "knowledge_query"
    KNOWLEDGE_UPDATE = "knowledge_update"
    OUTPUT_GENERATED = "output_generated"
    SKILL_COMPLETE = "skill_complete"
    SKILL_ERROR = "skill_error"
    SHUTDOWN = "shutdown"


class HookPriority(int, Enum):
    """Priority levels for hook execution order."""
    CRITICAL = 0
    HIGH = 50
    NORMAL = 100
    LOW = 200


@dataclass
class HookContext:
    """Context object passed to hook callbacks."""
    event: LifecycleEvent
    timestamp: datetime = field(default_factory=datetime.now)
    skill_name: Optional[str] = None
    sub_skill_name: Optional[str] = None
    data: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert context to dictionary for serialization."""
        return {
            "event": self.event.value,
            "timestamp": self.timestamp.isoformat(),
            "skill_name": self.skill_name,
            "sub_skill_name": self.sub_skill_name,
            "data": self.data,
            "metadata": self.metadata,
        }


@dataclass
class HookRegistration:
    """Registration data for a single hook."""
    event: LifecycleEvent
    callback: Callable[[HookContext], Any]
    priority: HookPriority = HookPriority.NORMAL
    once: bool = False
    enabled: bool = True
    name: Optional[str] = None
    call_count: int = 0

    def should_invoke(self) -> bool:
        """Determine if hook should be invoked."""
        if not self.enabled:
            return False
        if self.once and self.call_count > 0:
            return False
        return True

    def invoke(self, context: HookContext) -> Any:
        """Invoke the hook callback with error handling."""
        self.call_count += 1
        try:
            return self.callback(context)
        except Exception as e:
            print(f"[HOOK ERROR] {self.name or 'unnamed'}: {e}", flush=True)
            return None


class HookManager:
    """
    Centralized hook management system for skill lifecycle events.

    Features:
    - Event-based hook registration
    - Priority-based execution order
    - One-time hook support
    - Enable/disable without removal
    - Thread-safe hook execution
    """

    def __init__(self):
        self._hooks: Dict[LifecycleEvent, List[HookRegistration]] = {}
        self._lock = threading.Lock()
        self._event_history: List[HookContext] = []
        self._max_history = 1000

    def register(
        self,
        event: LifecycleEvent,
        callback: Callable[[HookContext], Any],
        priority: HookPriority = HookPriority.NORMAL,
        once: bool = False,
        name: Optional[str] = None,
    ) -> 'HookManager':
        """
        Register a hook for a specific lifecycle event.

        Args:
            event: The lifecycle event to hook
            callback: Function to call when event occurs
            priority: Execution order (lower = earlier)
            once: If True, hook fires only once
            name: Optional name for debugging/management

        Returns:
            self for method chaining
        """
        registration = HookRegistration(
            event=event,
            callback=callback,
            priority=priority,
            once=once,
            name=name,
        )

        with self._lock:
            if event not in self._hooks:
                self._hooks[event] = []
            self._hooks[event].append(registration)
            self._hooks[event].sort(key=lambda h: h.priority)

        return self

    def unregister(self, event: LifecycleEvent, name: Optional[str] = None) -> int:
        """
        Unregister hooks for an event.

        Args:
            event: The lifecycle event
            name: Optional specific hook name to remove

        Returns:
            Number of hooks removed
        """
        with self._lock:
            if event not in self._hooks:
                return 0

            if name is None:
                count = len(self._hooks[event])
                self._hooks[event] = []
                return count

            original_length = len(self._hooks[event])
            self._hooks[event] = [h for h in self._hooks[event] if h.name != name]
            return original_length - len(self._hooks[event])

    def emit(self, event: LifecycleEvent, context: Optional[HookContext] = None) -> List[Any]:
        """
        Emit a lifecycle event and execute registered hooks.

        Args:
            event: The event to emit
            context: Optional context, will create default if None

        Returns:
            List of hook return values
        """
        if context is None:
            context = HookContext(event=event)

        results = []

        with self._lock:
            self._event_history.append(context)
            if len(self._event_history) > self._max_history:
                self._event_history.pop(0)

            if event not in self._hooks:
                return results

            hooks_to_invoke = [h for h in self._hooks[event] if h.should_invoke()]

        for hook in hooks_to_invoke:
            result = hook.invoke(context)
            results.append(result)

        return results

    def emit_async(self, event: LifecycleEvent, context: Optional[HookContext] = None) -> None:
        """
        Emit event asynchronously (hooks run in background).

        Args:
            event: The event to emit
            context: Optional context object
        """
        import threading

        def emit_thread():
            self.emit(event, context)

        thread = threading.Thread(target=emit_thread, daemon=True)
        thread.start()

    def get_history(self, event: Optional[LifecycleEvent] = None, limit: int = 100) -> List[HookContext]:
        """
        Get event history.

        Args:
            event: Optional filter by specific event
            limit: Maximum number of events to return

        Returns:
            List of event contexts
        """
        with self._lock:
            if event is None:
                return list(self._event_history[-limit:])
            return [c for c in self._event_history if c.event == event][-limit:]

    def clear_history(self) -> None:
        """Clear event history."""
        with self._lock:
            self._event_history = []

    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about hook registrations and invocations."""
        with self._lock:
            stats = {
                "total_registrations": sum(len(hooks) for hooks in self._hooks.values()),
                "events_with_hooks": len(self._hooks),
                "total_events_emitted": len(self._event_history),
                "hooks_by_event": {
                    event.value: len(hooks) for event, hooks in self._hooks.items()
                },
                "total_hook_invocations": sum(
                    h.call_count for hooks in self._hooks.values() for h in hooks
                ),
            }
            return stats


# Global hook manager instance
_global_hook_manager = HookManager()


def get_hook_manager() -> HookManager:
    """Get the global hook manager instance."""
    return _global_hook_manager


def on(
    event: LifecycleEvent,
    priority: HookPriority = HookPriority.NORMAL,
    once: bool = False,
    name: Optional[str] = None,
):
    """
    Decorator for registering hook functions.

    Usage:
        @on(LifecycleEvent.SUB_SKILL_START)
    def log_skill_start(context: HookContext):
        print(f"Skill {context.sub_skill_name} started")

    Args:
        event: The lifecycle event to hook
        priority: Execution priority
        once: Fire only once
        name: Optional hook name
    """
    def decorator(func: Callable[[HookContext], Any]):
        _global_hook_manager.register(
            event=event,
            callback=func,
            priority=priority,
            once=once,
            name=name or func.__name__,
        )
        return func
    return decorator


@contextmanager
def skill_lifecycle(skill_name: str, emit_events: bool = True):
    """
    Context manager for skill execution with automatic lifecycle events.

    Usage:
        with skill_lifecycle("sub-gather-requirements") as ctx:
            # Skill execution code
            ctx.data["result"] = perform_analysis()

    Args:
        skill_name: Name of the skill being executed
        emit_events: Whether to emit lifecycle events
    """
    context = HookContext(
        event=LifecycleEvent.SKILL_INVOKED,
        skill_name=skill_name,
    )

    if emit_events:
        _global_hook_manager.emit(LifecycleEvent.SKILL_INVOKED, context)

    start_time = time.time()
    error_occurred = False

    try:
        yield context

        if emit_events:
            _global_hook_manager.emit(
                LifecycleEvent.SKILL_COMPLETE,
                HookContext(
                    event=LifecycleEvent.SKILL_COMPLETE,
                    skill_name=skill_name,
                    data={"duration_seconds": time.time() - start_time},
                ),
            )

    except Exception as e:
        error_occurred = True
        if emit_events:
            _global_hook_manager.emit(
                LifecycleEvent.SKILL_ERROR,
                HookContext(
                    event=LifecycleEvent.SKILL_ERROR,
                    skill_name=skill_name,
                    data={"error": str(e), "type": type(e).__name__},
                ),
            )
        raise

    finally:
        if emit_events and not error_occurred:
            _global_hook_manager.emit(
                LifecycleEvent.SHUTDOWN,
                HookContext(
                    event=LifecycleEvent.SHUTDOWN,
                    skill_name=skill_name,
                    data={"duration_seconds": time.time() - start_time},
                ),
            )


def emit_event(event: LifecycleEvent, **kwargs) -> List[Any]:
    """
    Emit a lifecycle event with keyword arguments as context data.

    Args:
        event: The event to emit
        **kwargs: Data to include in the hook context

    Returns:
        List of hook return values
    """
    context = HookContext(event=event, data=kwargs)
    return _global_hook_manager.emit(event, context)


# Built-in hooks

def setup_builtin_hooks() -> None:
    """Register built-in monitoring and logging hooks."""
    config = None

    try:
        from config.settings import get_config
        config = get_config()
    except ImportError:
        pass

    @on(LifecycleEvent.SKILL_INVOKED, priority=HookPriority.CRITICAL, name="log_skill_invocation")
    def log_invocation(context: HookContext) -> None:
        """Log skill invocation with metadata."""
        if config and config.log_level.value in ("DEBUG", "INFO"):
            timestamp = context.timestamp.isoformat()
            skill = context.skill_name or "unknown"
            print(f"[INVOKED] {timestamp} | {skill}", flush=True)

    @on(LifecycleEvent.SUB_SKILL_ERROR, priority=HookPriority.CRITICAL, name="log_sub_skill_error")
    def log_error(context: HookContext) -> None:
        """Log sub-skill errors."""
        timestamp = context.timestamp.isoformat()
        skill = context.sub_skill_name or "unknown"
        error = context.data.get("error", "Unknown error")
        print(f"[ERROR] {timestamp} | {skill} | {error}", flush=True)

    @on(LifecycleEvent.QUALITY_GATE_FAIL, priority=HookPriority.HIGH, name="track_quality_gate_failures")
    def track_gate_failures(context: HookContext) -> None:
        """Track quality gate failures for monitoring."""
        gate_id = context.data.get("gate_id", "unknown")
        sub_skill = context.sub_skill_name or "main"
        print(f"[GATE FAIL] {gate_id} in {sub_skill}", flush=True)

    @on(LifecycleEvent.DEGRADATION_CHANGE, priority=HookPriority.HIGH, name="log_degradation_changes")
    def log_degradation(context: HookContext) -> None:
        """Log degradation level changes."""
        from_level = context.data.get("from_level", -1)
        to_level = context.data.get("to_level", -1)
        reason = context.data.get("reason", "unknown")
        print(f"[DEGRADATION] {from_level} → {to_level} | {reason}", flush=True)


# Initialize built-in hooks on module load
setup_builtin_hooks()


if __name__ == "__main__":
    import json

    print("=== Hook Manager Test ===")

    @on(LifecycleEvent.SKILL_INVOKED, name="test_hook")
    def test_hook(context: HookContext):
        print(f"Test hook invoked for {context.skill_name}")

    with skill_lifecycle("test-skill"):
        print("Executing test skill...")

    stats = get_hook_manager().get_stats()
    print(json.dumps(stats, indent=2))

    history = get_hook_manager().get_history(limit=5)
    print("\nRecent events:")
    for ctx in history:
        print(f"  - {ctx.event.value} at {ctx.timestamp}")
