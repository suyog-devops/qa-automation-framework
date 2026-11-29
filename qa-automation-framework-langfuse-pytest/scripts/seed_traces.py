"""
Seed dummy traces into Langfuse so API tests have predictable data to query.

This is NOT a test. Run it manually (or from a fixture later) to populate your
Langfuse project:

    python scripts/seed_traces.py

Reads credentials from .env (LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY) and the
host below. Targets the langfuse==5.x (OTel-based) SDK.
"""

import os

from dotenv import load_dotenv
from langfuse import Langfuse

# How many dummy traces to create per run.
NUM_TRACES = 3
# Distinctive marker so tests can filter to *our* seeded data (by trace name).
SEED_NAME = "qa-seed-trace"
# Match your Langfuse project's region.
HOST = "https://cloud.langfuse.com"


def main():
    load_dotenv()

    langfuse = Langfuse(
        public_key=os.environ["LANGFUSE_PUBLIC_KEY"],
        secret_key=os.environ["LANGFUSE_SECRET_KEY"],
        host=HOST,
    )

    # Fail fast with a clear message if credentials/host are wrong.
    if not langfuse.auth_check():
        raise SystemExit("Langfuse auth failed - check keys in .env and HOST region.")

    trace_ids = []
    for i in range(NUM_TRACES):
        # Root span -> becomes the trace. Nested generation -> an observation
        # carrying token usage, so observation/usage tests have data later.
        with langfuse.start_as_current_observation(
            name=SEED_NAME,
            as_type="span",
            input={"prompt": f"What is QA? (seed #{i})"},
            output={"answer": "Quality Assurance"},
            metadata={"seed": True, "source": "seed_traces.py"},
        ) as root:
            trace_ids.append(langfuse.get_current_trace_id())

            with langfuse.start_as_current_observation(
                name="llm-call",
                as_type="generation",
                model="gpt-4o-mini",
                input=[{"role": "user", "content": "What is QA?"}],
                output="Quality Assurance",
                usage_details={"input": 12, "output": 8, "total": 20},
            ):
                pass

    # REQUIRED: the SDK batches async; without flush the process may exit
    # before anything is uploaded.
    langfuse.flush()

    print(f"Seeded {NUM_TRACES} trace(s) named '{SEED_NAME}'.")
    print("Trace IDs:")
    for tid in trace_ids:
        print(f"  {tid}")
    print("\nNote: ingestion is async - allow a few seconds before querying the API.")


if __name__ == "__main__":
    main()
