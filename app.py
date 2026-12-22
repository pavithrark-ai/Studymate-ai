
import gradio as gr

def create_plan(subjects, hours):
    try:
        entries = []

        for line in subjects.strip().split("\n"):
            if not line.strip():
                continue

            name, days, topics = line.split(",")
            days = int(days.strip())
            topics = int(topics.strip())

            if days < 1 or topics < 0 or not name.strip():
                return "Please check your subject details."

            score = topics / days
            entries.append((name.strip(), days, topics, score))

        if not entries:
            return "Please enter your subjects first."

        entries.sort(key=lambda x: x[3], reverse=True)
        total = sum(x[3] for x in entries)

        result = "# 🚨 Your Deadline Rescue Report\n\n"
        result += "### 📌 Subject Priority Ranking\n\n"
        result += "| Rank | Subject | Days left | Topics left |\n"
        result += "|---|---|---:|---:|\n"

        for i, (name, days, topics, score) in enumerate(entries, 1):
            result += f"| {i} | {name} | {days} | {topics} |\n"

        result += f"\n### 📅 Your Daily Study Schedule\n\n"
        result += f"Available time: **{hours} hours**\n\n"

        for name, days, topics, score in entries:
            allocated = hours * score / total if total else 0
            result += f"- **{name}:** {allocated:.1f} hours\n"

        result += "\n### 💡 Smart Study Tips\n\n"
        result += "- Start with your highest-priority subject.\n"
        result += "- Take short breaks between study sessions.\n"
        result += "- Review completed topics regularly.\n"
        result += "- Update your remaining topics as you progress.\n"

        result += "\n*Priority is calculated using topics remaining divided by days left.*"

        return result

    except:
        return "Invalid format. Example:\nMathematics, 5, 8\nScience, 10, 6"

with gr.Blocks(theme=gr.themes.Soft(), title="StudyMate AI") as app:

    gr.Markdown("""
    # 📚 StudyMate AI
    ### Your personal smart study companion
    Plan smarter. Manage deadlines. Study with confidence.
    """)

    gr.Markdown("## 🚨 Deadline Rescue")

    subjects = gr.Textbox(
        label="Enter your subjects",
        placeholder="Mathematics, 5, 8\nScience, 10, 6\nEnglish, 3, 4",
        lines=5
    )

    hours = gr.Slider(
        minimum=1,
        maximum=8,
        value=2,
        step=1,
        label="Available study hours per day"
    )

    generate = gr.Button("✨ Generate My Study Plan", variant="primary")

    output = gr.Markdown(label="Your Study Plan")

    generate.click(
        fn=create_plan,
        inputs=[subjects, hours],
        outputs=output
    )

    gr.Markdown("""
    ---
    Made with ❤️ for students.
    """)

app.launch(share=True)
