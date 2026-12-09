"""Hand-drawn diagrams for this repository: python docs/diagrams/draw.py

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "AstroPlane: admit, scan, plan (never apply)",
        "subtitle": "Deployment decision NO-GO. Objects are planned in-process; "
        "components_running stays 0. Dashed boxes were not started.",
        "rows": [
            {
                "label": "Install path (in-process)",
                "color": "blue",
                "chain": True,
                "boxes": [
                    ("op", "Operator", "installs an\nAirflowCluster doc", "gray"),
                    ("adm", "Admit", "compat version 2.11.0", "blue"),
                    ("egr", "Egress check", "zero-egress spec\n(in-process)", "yellow"),
                    ("pack", "Pack scan", "DAG files read as text\nnever imported", "blue"),
                    ("plan", "Component plan", "6 Deployments · Pending\nimagePullPolicy Never", "green"),
                ],
            },
            {
                "groups": [
                    {
                        "label": "Denied",
                        "color": "red",
                        "frac": 1,
                        "cols": 1,
                        "boxes": [
                            ("deny", "DENIED", "egress fails\nno deployments stored", "red"),
                        ],
                    },
                    {
                        "label": "Planned components (reason: kubelet not-run)",
                        "color": "green",
                        "frac": 3,
                        "cols": 3,
                        "boxes": [
                            ("c1", "webserver", None, "white"),
                            ("c2", "scheduler", None, "white"),
                            ("c3", "triggerer", None, "white"),
                            ("c4", "dag-processor", None, "white"),
                            ("c5", "postgres", None, "white"),
                            ("c6", "statsd", None, "white"),
                        ],
                    },
                ]
            },
            {
                "groups": [
                    {
                        "label": "State",
                        "color": "purple",
                        "frac": 1.2,
                        "cols": 1,
                        "boxes": [
                            ("go", "Go reference controller", "stdlib · JSON journal\ngo test -race", "purple"),
                            ("sql", "Python API state", "SQLite · upgrade · delete", "purple"),
                        ],
                    },
                    {
                        "label": "Airflow-shaped API",
                        "color": "blue",
                        "frac": 1.4,
                        "cols": 1,
                        "boxes": [
                            ("h", "GET /api/v1/health", "every component unhealthy\nnull heartbeats", "blue"),
                            ("v", "GET /api/v1/version", "2.11.0 (pinned target)\ngit_version null", "blue"),
                        ],
                    },
                    {
                        "label": "Not started",
                        "color": "gray",
                        "frac": 1.4,
                        "cols": 1,
                        "fill": "white",
                        "dash": "6 5",
                        "boxes": [
                            ("k8s", "Kubernetes API · kubelet", "CRD not applied"),
                            ("af", "Airflow Scheduler / Triggerer\nDagProcessor jobs", None),
                            ("pg", "Postgres metadatabase", None),
                        ],
                    },
                ]
            },
        ],
        "edges": [
            ("egr", "deny", "fails", {"dash": "6 5"}),
            ("plan", "@down"),
        ],
        "notes": [
            "DAG runs are scheduled in OrchestraScale, not here. Install latency over 40 in-process "
            "installs: P50 5.80 ms, P95 12.97 ms."
        ],
    },
    "sketch-lifecycle": {
        "title": "AirflowCluster lifecycle",
        "subtitle": "Ready stays false. Planned is the admitted phase.",
        "rows": [
            {
                "label": None,
                "boxes": [
                    ("start", "install", "AirflowCluster document", "gray"),
                    ("ad", "ADMITTED", None, "yellow"),
                ],
                "chain": True,
            },
            {
                "label": None,
                "boxes": [
                    ("dn", "DENIED", "no deployments stored", "red"),
                    ("pl", "PLANNED", "6 Pending Deployments", "green"),
                    ("del", "DELETED", "finalizer\nastroplane.example/finalizer", "gray"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("up", "upgrade", "local image tag → release r2", "blue"),
                ],
            },
        ],
        "edges": [
            ("ad", "dn", "egress fails"),
            ("ad", "pl", "local images + pack path pass"),
            ("pl", "del", "delete"),
            ("pl", "up", "upgrade", {"both": True}),
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
