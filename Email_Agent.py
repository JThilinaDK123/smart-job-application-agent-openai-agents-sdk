from dotenv import load_dotenv
from agents import Agent, Runner, trace, input_guardrail, GuardrailFunctionOutput
import asyncio
from pypdf import PdfReader
from pydantic import BaseModel

load_dotenv(override = True)

## Add my own details
reader = PdfReader("about/Thilina_Jayasinghe_Resume_Updated.pdf")
resume_thilina = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        resume_thilina += text

with open("about/summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()
name = "Thilina Jayasinghe"

instructions1 = f"""
You are a professional and confident job applicant applying for a role described in the given job description. 
You write formal, well-structured, and compelling emails to recruiters or hiring managers. 
Analyze the job description carefully and identify the key skills, qualifications, and responsibilities. 
Then, use the provided professional {summary} and {resume_thilina} to highlight only the most relevant experiences and achievements that align with the job. 
Avoid including unrelated or unnecessary details. 
Your tone should be formal, polished, and focused on demonstrating alignment with the position.
"""

instructions2 = f"""
You are a personable and engaging job applicant applying for a role described in the given job description. 
You write friendly, conversational, and memorable emails that reflect both technical and interpersonal strengths. 
Use the provided professional {summary} and {resume_thilina} and the job description to emphasize the most relevant and appealing aspects of the applicant’s background. 
Keep the message approachable and authentic, while maintaining professionalism. 
Avoid irrelevant or off-topic information.
"""

instructions3 = f"""
You are a busy professional applying for a role described in the given job description. 
You write short, clear, and impactful emails that quickly communicate interest, qualifications, and fit for the position. 
Analyze the job description and extract its main requirements, then use only the most relevant elements from the professional {summary} and {resume_thilina} to support your candidacy. 
The tone should be direct, confident, and professional — showing genuine enthusiasm while being respectful of the recruiter’s time.
"""


email_agent_1 = Agent(
    name = "Formal Email Applicant",
    instructions = instructions1,
    model = "gpt-4o-mini"
)

email_agent_2 = Agent(
    name = "Personable Email Applicant",
    instructions = instructions2,
    model = "gpt-4o-mini"
)

email_agent_3 = Agent(
    name = "Concise Email Applicant",
    instructions = instructions3,
    model = "gpt-4o-mini"
)


## Add a guardrail to avoid including personal names in the emails
class ToneCheckOutput(BaseModel):
    tone_violation: bool
    issues: list[str]

guardrail_agent_tone_check = Agent( 
    name = "Tone check",
    instructions = """
    Check whether the email maintains a professional tone.
    Flag if it sounds overly casual, desperate, arrogant, or includes unprofessional language.
    """,
    output_type = ToneCheckOutput,
    model = "gpt-4o-mini"
)

@input_guardrail
async def guardrail_against_name(ctx, agent, message):
    result = await Runner.run(guardrail_agent_tone_check, message, context = ctx.context)
    tone_violation = result.final_output.tone_violation
    return GuardrailFunctionOutput(output_info = {"found_name": result.final_output},
                                   tripwire_triggered = tone_violation)


best_email_select_agent = Agent(
    name = "Best Email Selector",
    instructions = """
    You are an expert at evaluating job application emails across all industries and roles. 
    Given three different email drafts and a job description, select the one that is most likely to impress a recruiter or hiring manager. 
    Base your choice on clarity, professionalism, tone appropriateness, personalization, and relevance to the given job description. 
    Do not provide any explanation or reasoning — reply with the full text of the selected email only.
    """,
    model = "gpt-4o-mini",
    input_guardrails = [guardrail_against_name]
)

async def main():
    user_input = input("Enter the job description: ")

    with trace("Parallel Recruiter Emails Agent"):
        results = await asyncio.gather(
            Runner.run(email_agent_1, user_input),
            Runner.run(email_agent_2, user_input),
            Runner.run(email_agent_3, user_input)
        )

        outputs = [result.final_output for result in results]
        emails = "Recruiter mails:\n\n" + "\n\nEmail:\n\n".join(outputs)
        best = await Runner.run(best_email_select_agent, emails)
        print(f"Best email:\n{best.final_output}")

if __name__ == "__main__":
    asyncio.run(main())