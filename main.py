import time
from datetime import datetime, timedelta
from agent_liveness_monitor.monitor import LivenessMonitor

def simulate_agent_activity(monitor: LivenessMonitor):
    """
    Simulates an agent's activity over time, including a period of inactivity.
    """
    agent_id = "my-research-agent-001"
    
    print("\n--- Simulating Agent Activity ---")

    # Phase 1: Agent is active
    current_time = datetime.utcnow()
    print(f"\n[{current_time.isoformat()}] Phase 1: Agent '{agent_id}' is active.")
    for i in range(5):
        monitor.report_activity(agent_id, current_time)
        stuck = monitor.check_liveness(current_time)
        if stuck:
            print(f"[{current_time.isoformat()}] Detected stuck agents: {list(stuck.keys())}")
        current_time += timedelta(seconds=10) # Report activity every 10 seconds
        time.sleep(0.1) # Simulate some work

    # Phase 2: Agent becomes inactive (walking-dead state)
    inactivity_start_time = current_time
    print(f"\n[{inactivity_start_time.isoformat()}] Phase 2: Agent '{agent_id}' goes silent for a while...")
    
    # Simulate time passing beyond the timeout
    current_time += timedelta(seconds=monitor.inactivity_timeout.total_seconds() + 20) 
    
    stuck = monitor.check_liveness(current_time)
    if stuck:
        print(f"[{current_time.isoformat()}] Detected stuck agents: {list(stuck.keys())}")
    else:
        print(f"[{current_time.isoformat()}] No stuck agents detected yet (should not happen here).")

    current_time += timedelta(seconds=10) # Let a bit more time pass to ensure detection
    stuck = monitor.check_liveness(current_time)
    if stuck:
        print(f"[{current_time.isoformat()}] Detected stuck agents: {list(stuck.keys())}")
    else:
        print(f"[{current_time.isoformat()}] Still no stuck agents detected (ERROR in simulation logic).")


    # Phase 3: Agent recovers or is restarted (reports activity again)
    recovery_time = current_time + timedelta(seconds=10)
    print(f"\n[{recovery_time.isoformat()}] Phase 3: Agent '{agent_id}' reports activity again (restarted/recovered).")
    monitor.report_activity(agent_id, recovery_time)
    stuck = monitor.check_liveness(recovery_time)
    if not stuck:
        print(f"[{recovery_time.isoformat()}] Agent '{agent_id}' is now active again.")
    else:
        print(f"[{recovery_time.isoformat()}] Agent '{agent_id}' is still detected as stuck (ERROR in recovery logic).")

    print("\n--- Simulation Complete ---")
    print("\nFinal Agent States:")
    for agent_id, state in monitor.agent_states.items():
        print(f"  Agent ID: {agent_id}, Status: {state.status}, Last Activity: {state.last_activity_timestamp.isoformat()}")


if __name__ == "__main__":
    # Initialize monitor with a 30-second inactivity timeout for demonstration
    liveness_monitor = LivenessMonitor(inactivity_timeout_seconds=30)
    simulate_agent_activity(liveness_monitor)
