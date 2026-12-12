from datetime import datetime, timedelta
import pytest
from agent_liveness_monitor.monitor import LivenessMonitor, AgentState

def test_monitor_initialization():
    monitor = LivenessMonitor(inactivity_timeout_seconds=60)
    assert monitor.inactivity_timeout == timedelta(seconds=60)
    assert len(monitor.agent_states) == 0

def test_report_activity_new_and_existing():
    monitor = LivenessMonitor(inactivity_timeout_seconds=30)
    now = datetime.utcnow()
    
    monitor.report_activity("agent-1", now)
    assert "agent-1" in monitor.agent_states
    assert monitor.agent_states["agent-1"].status == "active"
    assert monitor.agent_states["agent-1"].last_activity_timestamp == now

    # Update activity
    later = now + timedelta(seconds=10)
    monitor.report_activity("agent-1", later)
    assert monitor.agent_states["agent-1"].last_activity_timestamp == later

def test_detect_stuck_agent():
    monitor = LivenessMonitor(inactivity_timeout_seconds=30)
    start_time = datetime.utcnow()
    
    monitor.report_activity("agent-2", start_time)
    
    # Check liveness before timeout
    stuck = monitor.check_liveness(start_time + timedelta(seconds=10))
    assert "agent-2" not in stuck
    assert monitor.get_agent_status("agent-2").status == "active"

    # Check liveness after timeout
    timeout_time = start_time + timedelta(seconds=35)
    stuck = monitor.check_liveness(timeout_time)
    assert "agent-2" in stuck
    assert monitor.get_agent_status("agent-2").status == "stuck"

    # Subsequent check within same stuck period should not re-alert/return in stuck dict
    stuck_again = monitor.check_liveness(timeout_time + timedelta(seconds=5))
    assert "agent-2" not in stuck_again

def test_agent_recovery():
    monitor = LivenessMonitor(inactivity_timeout_seconds=30)
    start_time = datetime.utcnow()
    
    monitor.report_activity("agent-3", start_time)
    
    # Push into stuck state
    timeout_time = start_time + timedelta(seconds=35)
    monitor.check_liveness(timeout_time)
    assert monitor.get_agent_status("agent-3").status == "stuck"

    # Recover
    recovery_time = timeout_time + timedelta(seconds=5)
    monitor.report_activity("agent-3", recovery_time)
    assert monitor.get_agent_status("agent-3").status == "active"
    assert monitor.get_agent_status("agent-3").last_activity_timestamp == recovery_time
