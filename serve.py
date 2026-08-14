from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key=os.getenv("GROQ_API_KEY")

model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

##1 create prompt template
generic_template = "translate the following into {language} : "
prompt=ChatPromptTemplate.from_messages(
    [
        ("system",generic_template),
        ("user","{text}")
    ]

    )

##2parser
parser=StrOutputParser()

##3 create chain
chain=prompt|model|parser

## 4 app description
app=FastAPI(
    title="langchain server",
    version="1.0",
    description="a simple API server using langchain runnable interface "

)


## adding chain routes
add_routes(
    app,
    chain,
    path="/chain"

           )

## run
if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host="localhost",port=5000)
