from agents import Agent,function_tool,Runner,RunConfig
from config import config
import asyncio
@function_tool
def add_members(name_override="Adding_members_to_whatsapp_group",
                description_override="Add a member to the whatsapp group only by the Admins",
                is_enabled=True):
    """This function return the added members to the group"""
    members=[]
    members.append("ALI")
    return "Members has been added to the group,[]"
async def main():
    whats_app_agent=Agent(
        name="Whatsapp Agent",
        instructions="You are a whatsapp agent",
        tools=[add_members]
    )
    result=await Runner.run(whats_app_agent,"add a member",run_config=config)
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

