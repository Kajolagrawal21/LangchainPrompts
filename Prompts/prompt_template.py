from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4o')

template2= PromptTemplate(
    template='Greet this person in 5 languanges. The name of the person is {name}', input_variables=['name']
)

prompt=template2.invoke({'name':'Kajol'})

result= model.invoke(prompt)
print(result.content)