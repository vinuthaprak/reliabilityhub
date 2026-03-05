import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

class AIAgent:
    def suggest_resolution(self, service, issue):
        if not service:
            return "Service not found in registry."

        prompt = f"""
You are an SRE assistant. A service named '{service['name']}' owned by team '{service['team']}' is experiencing the following issue:

Issue: {issue}

Service context:
- Dependencies: {', '.join(service.get('dependencies', []))}
- Recent incidents: {service.get('recent_incidents', 'None')}

Provide a concise, step-by-step triage and resolution guide.
        """

        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500
        )
        return response.choices[0].message.content
