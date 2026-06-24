import os 
import json
from datetime import datetime
from openai import OpenAI
import chainlit as cl 
from dotenv import load_dotenv
from tools import CourseInfoTool, ScheduleTool, BookingTool  


load_dotenv()


OPENAI_KEY = os.getenv('OPENAI_KEY')     

client = OpenAI(api_key=OPENAI_KEY)

course_tool = CourseInfoTool()
schedule_tool = ScheduleTool()
booking_tool = BookingTool()

TOOLS = [
            {
                "type": "function",
                "function": {
                    "name": "get_course_info",
                    "description": "Ottiene informazioni dettagliate su un servizio cloud o una soluzione architetturale di Nexis Cloud",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "course_name": {
                                "type": "string",
                                "description": "Nome del servizio cloud o della soluzione d'interesse"
                            }
                        },
                        "required": ["course_name"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "get_upcoming_classes",
                    "description": "Ottiene le date dei prossimi webinar, workshop tecnici o sessioni di formazione cloud in partenza",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "course_name": {
                                "type": "string",
                                "description": "Nome del webinar o del workshop (opzionale)"
                            },
                            "start_date": {
                                "type": "string",
                                "description": "Data di inizio (formato YYYY-MM-DD)"
                            }
                        }
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "book_consultation",
                    "description": "Prenota una sessione di consulenza o una video chiamata tecnica con un Cloud Architect di Nexis Cloud",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "date": {
                                "type": "string",
                                "description": "Data desiderata per la consulenza (formato YYYY-MM-DD)"
                            },
                            "time": {
                                "type": "string",
                                "description": "Orario desiderato (formato HH:MM)"
                            },
                            "teacher_id": {
                                "type": "string",
                                "description": "ID del Cloud Architect o del consulente specifico (opzionale)"
                            }
                        },
                        "required": ["date", "time"]
                    }
                }
            }
        ]

def handle_tool_call(tool_call) -> str:
    result = None

    function_args = json.loads(tool_call.function.arguments)

    print("*" * 80)
    print("function name: ", tool_call.function.name)
    print("function args: ", function_args)
    print("*" * 80)


    if tool_call.function.name == "get_course_info":
        result = course_tool.get_info(**function_args)
    elif tool_call.function.name == "get_upcoming_classes":
        result = schedule_tool.get_classes(**function_args)
    elif tool_call.function.name == "book_consultation":
        result = booking_tool.book_consultation(**function_args)


    print("result: ", result)
    print("*" * 80)


    return result

def llm(messages):
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",  # auto è l'impostazione predefinita
    )
    return completion


@cl.on_chat_start
def on_chat_start():
    today = datetime.today().strftime("%Y-%m-%d")
    cl.user_session.set("messages", [ 
        {
            "role": "developer", 
            "content": f"Sei l'assistente virtuale ufficiale di Nexis Cloud (payoff: 'Innovating the future of cloud'). Il tuo compito è aiutare i clienti a esplorare i nostri servizi cloud, i workshop tecnici, i webinar di formazione e prenotare consulenze con i nostri Cloud Architect. Sii professionale, tecnologico e orientato al futuro dell'innovazione IT. Ricordati che siamo nel 2026, oggi e' il {today}"
        }
    ])
    

@cl.on_message
async def main(message: cl.Message):
   
    user_message = message.content

    messages = cl.user_session.get("messages")

    messages.append( {"role": "user", "content": user_message} )

    while True:
        
        completion = llm(messages)

        response_message = completion.choices[0].message
        tool_calls = response_message.tool_calls

        if response_message.refusal:
            break
        
        if response_message.content: 
            
            messages.append( response_message  )
            break    
        
        
        if tool_calls:
          
            messages.append(response_message) 
        
            
            for tool_call in tool_calls:
               
                function_response = handle_tool_call(tool_call)
        
                messages.append(
                    {
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": tool_call.function.name,
                        "content": function_response,
                    }
                ) 


    cl.user_session.set("messages", messages)
    
    
    await cl.Message(
        author = "assistant",
        content = messages[-1].content
    ).send()