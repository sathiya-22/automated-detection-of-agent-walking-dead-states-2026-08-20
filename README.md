The Real Problem: Automated Detection of Agent 'Walking-Dead' States

Agentic systems, especially long-running ones, can often enter unrecoverable "walking-dead" states where they become unresponsive or stuck in a loop, requiring manual intervention. This significantly hinders their utility in critical or autonomous deployments, increasing operational overhead and reducing reliability. Developers need a way to automatically detect these states to trigger alerts, restarts, or self-healing mechanisms.

Why this project shape/stack was chosen:

This prototype is implemented as a Python package, focusing on a clear, modular design. Python is a natural fit for this problem due to its extensive ecosystem for monitoring, data processing, and its prevalence in the AI/ML community. The core logic is designed as a `Monitor` class that can be integrated into existing agent runtimes or used as a standalone service. This allows for flexible deployment and easy extension. We use a simple in-memory state store for demonstration, but it could easily be swapped for Redis, a database, or a dedicated time-series store in a production environment.

Setup and usage instructions (zero API keys required):

1.  **Save the files:** Create a directory (e.g., `agent_liveness_monitor`) and save all the provided files into it.
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the example:**
    ```bash
    python main.py
    ```

This will simulate an agent's activity and demonstrate how the monitor detects a 'walking-dead' state based on inactivity. The `main.py` script uses fixture data (simulated agent activity) and does not require any LLM API keys.

Optional real-LLM adapter:

This prototype focuses purely on the *detection* of walking-dead states based on activity metrics, not on *reasoning* about the content of agent outputs. Therefore, no LLM adapter is provided or needed. The core problem here is about operational health monitoring, not semantic analysis of agent behavior.
