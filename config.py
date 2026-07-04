import asyncio
from dotenv import load_dotenv
import os
from dataclasses import dataclass




@dataclass
class Config:





    load_dotenv('.env.dev')





    BOT_TOKEN=os.getenv('BOT_TOKEN', '')




config = Config()
