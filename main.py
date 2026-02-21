from pydantic import  BaseModel, Field
from typing import List, Literal
from datetime import datetime, timezone

class EmailTool(BaseModel):

    recipients:List[str] = Field(
        ...,
        description="list of recipints with their email like orange@apple.com apple@oranage.com"
    )

    subject:str = Field(
        ...,
        description="title of mail subject",
        max_length=100
    )


    body:str = Field(
        ...,
        description="body of the mal",
        max_length=100
    )

    priority: Literal["low", "high"] = Field(
        description="priority of the mail",
        default="low"
    )



def main():
    import json

    # Print the JSON schema
    schema = EmailTool.model_json_schema()
    print("EmailTool JSON Schema:")
    print(json.dumps(schema, indent=2))

    print("\n" + "="*50 + "\n")



if __name__ == "__main__":
    main()
