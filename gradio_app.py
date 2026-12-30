"""3.1 Deployment using Gradio."""
import os
import gradio as gr
from pipeline import run_pipeline


def handle(schema, question):
    try:
        ticket = run_pipeline(schema, question)
    except Exception as e:
        return "", f"Could not reach Gemini. Check your API key/model name. Details: {e}"
    sql = ticket["reply"]["sql_query"] if ticket["status"] == "GENERATED" else ""
    return sql, ticket


with gr.Blocks(title="Text-to-SQL Generator") as demo:
    gr.Markdown("# Text-to-SQL Generator\nLangChain + Gemini, with caching, tracing and guardrails.")
    schema_box = gr.Textbox(label="Database context", value="Table users(id, name, age, city)", lines=3)
    question_box = gr.Textbox(label="Question", value="Show all users older than 25")
    run_btn = gr.Button("Run", variant="primary")
    sql_out = gr.Code(label="Generated SQL", language="sql")
    ticket_out = gr.JSON(label="Support ticket")
    run_btn.click(handle, inputs=[schema_box, question_box], outputs=[sql_out, ticket_out])

if __name__ == "__main__":
    # Render (and similar hosts) assign a port via the PORT env var and need
    # the app to listen on 0.0.0.0, not just localhost. Locally, PORT is
    # unset, so this still falls back to the usual 127.0.0.1:7860 behavior.
    port = int(os.environ.get("PORT", 7860))
    host = "0.0.0.0" if "PORT" in os.environ else "127.0.0.1"
    demo.launch(server_name=host, server_port=port)
