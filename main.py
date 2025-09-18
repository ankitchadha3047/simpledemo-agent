# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import asyncio
import time

import agent
from dotenv import load_dotenv
from google.adk.agents.run_config import RunConfig
from google.adk.cli.utils import logs
from google.adk.runners import InMemoryRunner
from google.adk.sessions.session import Session
from google.genai import types

load_dotenv(override=True)
logs.log_to_tmp_folder()


async def main():
  app_name = 'simpledemo_app'
  user_id = 'demo_user'
  
  runner = InMemoryRunner(
      agent=agent.root_agent,
      app_name=app_name,
  )
  
  session = await runner.session_service.create_session(
      app_name=app_name, user_id=user_id
  )

  async def run_prompt(session: Session, new_message: str):
    """Run a prompt and print the response."""
    content = types.Content(
        role='user', parts=[types.Part.from_text(text=new_message)]
    )
    print('** User says:', content.model_dump(exclude_none=True))
    
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=content,
    ):
      if event.content.parts and event.content.parts[0].text:
        print(f'** {event.author}: {event.content.parts[0].text}')

  start_time = time.time()
  print('SimpleDemo Agent - Starting Demo')
  print('Start time:', start_time)
  print('------------------------------------')
  
  # Demo interactions
  await run_prompt(session, 'Hi there!')
  await run_prompt(session, 'Please greet me, my name is Alice')
  await run_prompt(session, 'Roll a dice')
  await run_prompt(session, 'Roll the dice again')
  await run_prompt(session, 'Tell me a joke')
  await run_prompt(session, 'Give me a math problem')
  
  end_time = time.time()
  print('------------------------------------')
  print('End time:', end_time)
  print('Total time:', end_time - start_time)
  print('Demo completed!')


if __name__ == '__main__':
  asyncio.run(main())
