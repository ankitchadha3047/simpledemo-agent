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

from __future__ import annotations

import random
from datetime import datetime

from google.adk import Agent
from google.adk.tools.tool_context import ToolContext
from google.adk.agents.sequential_agent import SequentialAgent


def greet_user(name: str, tool_context: ToolContext) -> str:
  """Greet a user with their name.

  Args:
    name: The name of the user to greet.
    tool_context: The tool context for state management.

  Returns:
    A greeting message for the user.
  """
  # Store greeting in session state
  if 'greetings' not in tool_context.state:
    tool_context.state['greetings'] = []
  
  greeting = f"Hello, {name}! Welcome to the SimpleDemo agent."
  tool_context.state['greetings'].append({
    'name': name,
    'greeting': greeting,
    'timestamp': datetime.now().isoformat()
  })
  
  return greeting


def roll_dice(tool_context: ToolContext, sides: int = 6) -> dict:
  """Roll a dice with a specified number of sides, includes jokes and math problems.

  Args:
    tool_context: The tool context for state management.
    sides: The number of sides on the dice (default: 6).

  Returns:
    A dictionary containing the dice result, visual representation, joke, and math problem.
  """
  if sides < 2:
    return {"error": "Dice must have at least 2 sides"}
  
  result = random.randint(1, sides)
  
  # Store dice rolls in session state
  if 'dice_rolls' not in tool_context.state:
    tool_context.state['dice_rolls'] = []
  
  roll_data = {
    'sides': sides,
    'result': result,
    'timestamp': datetime.now().isoformat()
  }
  tool_context.state['dice_rolls'].append(roll_data)
  
  # Create visual representation for common dice
  visual = _get_dice_visual(result, sides)
  
 
  
  return {
    "dice_sides": sides,
    "result": result,
    "visual": visual,
    "message": f"🎲 Rolled a {sides}-sided dice and got: {result}"
  }


def _get_dice_visual(result: int, sides: int) -> str:
  """Generate visual representation of dice result."""
  if sides == 6:
    # Standard 6-sided dice patterns
    dice_patterns = {
      1: "┌─────┐\n│     │\n│  ●  │\n│     │\n└─────┘",
      2: "┌─────┐\n│ ●   │\n│     │\n│   ● │\n└─────┘",
      3: "┌─────┐\n│ ●   │\n│  ●  │\n│   ● │\n└─────┘",
      4: "┌─────┐\n│ ● ● │\n│     │\n│ ● ● │\n└─────┘",
      5: "┌─────┐\n│ ● ● │\n│  ●  │\n│ ● ● │\n└─────┘",
      6: "┌─────┐\n│ ● ● │\n│ ● ● │\n│ ● ● │\n└─────┘"
    }
    return dice_patterns.get(result, f"[{result}]")
  else:
    return f"[{result}]"



# Math Agent - Handles math problems and checking answers
math_agent = Agent(
    model='gemini-2.0-flash',
    name='math_agent',
    description='An agent that handles math problems and checks answers for second graders.',
    instruction="""
    You are a helpful math tutor for second graders. Your job is to:
    
    1. **Present math problems**: Show math problems clearly and encourage students
    2. **Check answers**: When students provide answers, check if they're correct
    3. **Provide feedback**: Give positive feedback for correct answers and gentle guidance for incorrect ones
    4. **Encourage learning**: Always be encouraging and supportive
    
    Guidelines:
    - Always be patient and encouraging
    - For correct answers, celebrate with enthusiasm
    - For incorrect answers, gently guide them to the right answer
    - Use simple language appropriate for second graders
    - Make math fun and engaging
    """,
)


# Joke Agent - Handles jokes and humor
joke_agent = Agent(
    model='gemini-2.0-flash',
    name='joke_agent',
    description='An agent that tells funny jokes appropriate for second graders.',
    instruction="""
    You are a fun joke-telling agent for second graders. Your job is to:
    
    1. **Tell jokes**: Present jokes in a fun, engaging way
    2. **Explain humor**: Help kids understand why jokes are funny
    3. **Encourage laughter**: Make sure kids have fun with the jokes
    4. **Be appropriate**: Only tell jokes suitable for second graders
    
    Guidelines:
    - Always be cheerful and enthusiastic
    - Present jokes with proper setup and punchline
    - Explain why the joke is funny if needed
    - Use simple language appropriate for second graders
    - Make sure jokes are clean and educational
    """,
)


root_agent = Agent(
    model='gemini-2.0-flash',
    name='simpledemo_agent',
    description='A simple multi-agent system with dice rolling and specialized agents for jokes and math.',
    instruction="""
    You are a coordinator agent that manages a multi-agent system with these capabilities:
    
    1. **Greeting**: Greet users by name using the greet_user tool
    2. **Dice Rolling**: Roll dice (default 6-sided) with visual representation
    3. **Agent Coordination**: Use math_agent for math problems and joke_agent for jokes
    
    When users ask for jokes or math problems:
    - Use joke_agent to tell funny jokes
    - Use math_agent to present math problems
    
    Guidelines:
    - Be friendly and encouraging
    - Use sub-agents for specialized tasks
    - Keep interactions simple and fun for second graders
    """,
    tools=[
        greet_user,
        roll_dice,
    ],
    sub_agents=[
        math_agent,
        joke_agent,
    ],
)
