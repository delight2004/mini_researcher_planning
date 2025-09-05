from agentic_patterns.tool_pattern.tool import Tool
import json
from react import ReactAgent


research_data = [ { "id": 1, "title": "AI in Ugandan Classrooms: Opportunities and Challenges", "authors": ["Grace Namusoke", "Daniel Okello"], "year": 2022, "abstract": "This paper explores the adoption of artificial intelligence in Ugandan secondary schools, highlighting both potential benefits for personalized learning and challenges such as lack of infrastructure." },
  { "id": 2, "title": "The Role of Mobile Learning in Higher Education in Africa", "authors": ["James Mugisha"], "year": 2021, "abstract": "A study on how mobile-based platforms are transforming higher education access in Africa, with a focus on low-cost, scalable solutions." },
  { "id": 3, "title": "Ethical Implications of AI in Education", "authors": ["Sarah Kamya", "Michael Otieno"], "year": 2023, "abstract": "The paper examines ethical concerns of using AI for student assessment, including fairness, transparency, and cultural biases." },
  { "id": 4, "title": "Mental Health Support through AI Chatbots in Universities", "authors": ["Lydia Atim"], "year": 2022, "abstract": "This research investigates AI-powered chatbots as mental health support tools for university students, addressing stigma and accessibility." },
  { "id": 5, "title": "Bridging the Digital Divide: Policies for AI in East Africa", "authors": ["Robert Kato"], "year": 2020, "abstract": "A policy-focused paper on strategies to reduce digital inequality and ensure equitable access to AI-driven technologies in East Africa." }
]

def search_dataset(query:str):
    matching_items = []
    for paper in research_data:
        paper_title = paper["title"]
        paper_abstract = paper["abstract"]

        if query.lower() in paper_title.lower() or query.lower() in paper_abstract:
          matching_items.append(paper)

    return matching_items

search_tool = Tool(
   name="search_dataset",
   fn=search_dataset,
   fn_signature=json.dumps({
      "name": "search_dataset",
      "description": "A tool for finding relevant research papers in our dataset by searching their titles and abstracts for a given query.",
      "arguments": [{
         "name": "query",
         "type": "string",
         "description": "The user's query or search term"
      }]
   })
)

# list of tools available to the agent
available_tools = [search_tool]

agent = ReactAgent(available_tools)

print("Mini Research Agent. Ask me to search for research papers. Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    
    response = agent.run(user_input)
    print(f"Agent: {response}")


