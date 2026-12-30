# Step 1 - Problem Understanding

**What is the actual problem?** Business users know what they want from a
database but cannot write SQL, so they wait on a technical team even for
simple reporting questions.

**Who is facing this problem?** Non-technical staff (sales, support,
operations) who need quick answers from company data.

**Why does this problem need to be solved?** It slows reporting, blocks
technical teams with small repeated requests, and risks incorrect or unsafe
queries if non-experts try to write SQL themselves.

**What solution are we proposing?** A LangChain pipeline that reads a plain
table schema and a plain-English question, analyses it for intent, clarity
and schema fit (in parallel), then routes it to either a generated SQL query
or a clear request for clarification/a safe refusal, logged as a support
ticket.

**Where does AI/an LLM help?** Interpreting free-form English, judging
whether a request is well-defined, and writing the SQL itself.

**What is the expected output?** A `sql_query` + explanation when the
request is clear and safe; otherwise a ticket explaining what is missing,
unclear or blocked, with no invented columns and no destructive statements.
