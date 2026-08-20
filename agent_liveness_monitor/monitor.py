from datetime import datetime, timedelta
from typing import Dict, Any, Optional

class AgentState:
    """Represents the current state and activity of an agent."""
    def __init__(self, agent_id: str, last_activity_timestamp: datetime):
        self.agent_id = agent_id
        self.last_activity_timestamp = last_activity_timestamp
        self.status: str = "active" # e.g., "active", "stuck", "restarting"
        self.metadata: Dict[str, Any] = {} # Additional agent-specific data

    def update_activity(self, timestamp: datetime):
        self.last_activity_timestamp = timestamp
        self.status = "active"

    def mark_stuck(self):
        self.status = "stuck"

class LivenessMonitor:
    """
    Monitors agent activity to detect 'walking-dead' states.
    A walking-dead state is detected if an agent hasn't reported activity
    within a specified timeout.
    """
    def __init__(self, inactivity_timeout_seconds: int = 300):
        self.inactivity_timeout = timedelta(seconds=inactivity_timeout_seconds)
        self.agent_states: Dict[str, AgentState] = {}

    def report_activity(self, agent_id: str, timestamp: Optional[datetime] = None):
        """
        Registers activity for a given agent.
        If the agent is new, it's added to the monitored list.
        """
        if timestamp is None:
            timestamp = datetime.utcnow()

        if agent_id not in self.agent_states:
            self.agent_states[agent_id] = AgentState(agent_id, timestamp)
            print(f"[{timestamp.isoformat()}] Monitored new agent: {agent_id}")
        else:
            self.agent_states[agent_id].update_activity(timestamp)
            # print(f"[{timestamp.isoformat()}] Activity reported for agent: {agent_id}")

    def check_liveness(self, current_time: Optional[datetime] = None) -> Dict[str, AgentState]:
        """
        Checks all monitored agents for inactivity.
        Returns a dictionary of agents detected as 'stuck'.
        """
        if current_time is None:
            current_time = datetime.utcnow()

        stuck_agents: Dict[str, AgentState] = {}
        for agent_id, state in self.agent_states.items():
            if current_time - state.last_activity_timestamp > self.inactivity_timeout:
                if state.status != "stuck": # Only report once
                    state.mark_stuck()
                    stuck_agents[agent_id] = state
                    print(f"[{current_time.isoformat()}] ALERT: Agent '{agent_id}' detected as STUCK due to inactivity!")
            elif state.status == "stuck" and current_time - state.last_activity_timestamp <= self.inactivity_timeout:
                # Agent recovered
                state.update_activity(state.last_activity_timestamp) # Reset status but keep last activity
                print(f"[{current_time.isoformat()}] Agent '{agent_id}' recovered from STUCK state.")
        return stuck_agents

    def get_agent_status(self, agent_id: str) -> Optional[AgentState]:
        """Returns the current state of a specific agent."""
        return self.agent_states.get(agent_id)
