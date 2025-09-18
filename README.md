# SimpleDemo Multi-Agent System

A multi-agent demonstration system built with the Agent Development Kit (ADK) that showcases coordinated agent capabilities including user greetings, dice rolling with visual representation, and specialized agents for math problems and jokes.

## Multi-Agent Architecture

This system consists of three coordinated agents:

### Main Coordinator Agent (SequentialAgent)
- **User Greeting**: Greets users by name and maintains a history of greetings
- **Dice Rolling**: Rolls dice with visual representation and coordinates sub-agents
- **Agent Coordination**: Manages and coordinates specialized sub-agents

### Math Agent (LlmAgent)
- **Math Problem Presentation**: Shows math problems clearly and encourages students
- **Answer Checking**: Verifies student answers and provides feedback
- **Educational Support**: Gives positive feedback for correct answers and gentle guidance for incorrect ones
- **Learning Encouragement**: Makes math fun and engaging for second graders

### Joke Agent (LlmAgent)
- **Joke Telling**: Presents jokes in a fun, engaging way
- **Humor Explanation**: Helps kids understand why jokes are funny
- **Entertainment**: Ensures kids have fun with age-appropriate humor
- **Educational Humor**: Provides clean, educational jokes suitable for second graders

### Multi-Agent Coordination
When rolling dice, the system coordinates multiple agents:
1. **Main Agent**: Rolls the dice and shows visual representation
2. **Joke Agent**: Presents a funny joke appropriate for second graders
3. **Math Agent**: Provides a math problem for the student to solve
4. **Coordination**: Ensures smooth interaction between all agents

## Agent Structure

```
simpledemo/
├── __init__.py          # Package initialization with agent import
├── agent.py             # Main agent configuration and tools
├── main.py              # Demo runner script
└── README.md            # This documentation
```

## Tools

### `greet_user(name: str, tool_context: ToolContext) -> str`
Greets a user with their name and stores the greeting in session state.

**Parameters:**
- `name`: The name of the user to greet
- `tool_context`: Tool context for state management

**Returns:** A personalized greeting message

### `roll_dice(tool_context: ToolContext, sides: int = 6) -> dict`
Rolls a dice with visual representation, funny jokes, and math problems.

**Parameters:**
- `tool_context`: Tool context for state management
- `sides`: Number of sides on the dice (default: 6)

**Returns:** Dictionary with dice result, visual representation, joke, math problem, and message

## Quick Start

### Option 1: Automated Setup (Recommended)

**For Unix/Linux/macOS:**
```bash
cd simpledemo
chmod +x setup.sh
./setup.sh
```

**For Windows:**
```bash
cd simpledemo
python setup.py
```

### Option 2: Manual Setup

1. **Install Python 3.8+** (if not already installed)

2. **Create virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp env.template .env
   # Edit .env file with your Google API key
   ```

5. **Run the demo:**
   ```bash
   python main.py
   ```

### Prerequisites

- **Python 3.8 or higher**
- **Google Cloud API Key** (get from [Google Cloud Console](https://console.cloud.google.com/))
- **Internet connection** (for API calls)

### Environment Setup

1. **Get Google API Key:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one
   - Enable Vertex AI API
   - Create credentials (API Key)

2. **Configure environment:**
   - Copy `env.template` to `.env`
   - Add your API key: `GOOGLE_API_KEY=your_actual_api_key_here`

### Running the Demo

```bash
# Activate virtual environment (if not already active)
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Run the demo
python main.py
```

The demo will run through several example interactions:
- Basic greeting
- Personalized greeting with name
- Dice rolling with coordinated joke and math agents
- Multiple dice rolls to see different jokes and problems
- Direct joke requests (handled by joke agent)
- Direct math problem requests (handled by math agent)

## Agent Configuration

The multi-agent system is configured with:

### Main Coordinator Agent
- **Type**: `Agent` (LlmAgent with sub-agents)
- **Model**: `gemini-2.0-flash`
- **Name**: `simpledemo_agent`
- **Tools**: Two essential tools for greeting and dice rolling
- **Sub-agents**: math_agent, joke_agent

### Math Agent
- **Type**: `LlmAgent` (requires model field)
- **Model**: `gemini-2.0-flash`
- **Name**: `math_agent`
- **Specialization**: Math problem handling and answer checking

### Joke Agent
- **Type**: `LlmAgent` (requires model field)
- **Model**: `gemini-2.0-flash`
- **Name**: `joke_agent`
- **Specialization**: Joke telling and humor explanation

## Session State

The agent maintains session state for:
- **Greetings History**: Stores all greetings with timestamps
- **Dice Rolls**: Tracks all dice rolls with sides, results, and timestamps
- **Math Questions**: Stores generated questions with answers and operation types
- **Tool Context**: Maintains state across tool calls

## Example Interactions

```
User: Hi there!
Agent: Hello! I'm the SimpleDemo agent. I can greet you, roll dice, generate math questions, and perform calculations.

User: Please greet me, my name is Alice
Agent: Hello, Alice! Welcome to the SimpleDemo agent.

User: Roll a dice
Agent: I'll roll a 6-sided dice for you!
[Tool call: roll_dice()]
Agent: 🎲 Rolled a 6-sided dice and got: 4
┌─────┐
│ ● ● │
│     │
│ ● ● │
└─────┘

[Joke Agent]: Here's a funny joke for you:
Q: Why don't elephants use computers?
A: Because they're afraid of the mouse!

[Math Agent]: And here's a math problem to solve:
What is 5 + 3?

User: Tell me a joke
Agent: [Joke Agent]: Here's a funny joke for you!
Q: What do you call a bear with no teeth?
A: A gummy bear!

User: Give me a math problem
Agent: [Math Agent]: Here's a math problem to solve:
What is 5 + 3?
```

## Extending the Agent

This simplified multi-agent system can be extended by:

1. **Adding More Sub-agents**: Create specialized agents for different tasks
2. **Enhanced Tools**: Add more tools to the main coordinator agent
3. **Custom Instructions**: Modify agent instructions to change behavior
4. **Additional Models**: Experiment with different LLM models for sub-agents

## Troubleshooting

### Common Issues

**1. ModuleNotFoundError: No module named 'google.adk'**
- Solution: Make sure you're in the virtual environment and have installed requirements
- Run: `source .venv/bin/activate && pip install -r requirements.txt`

**2. Authentication Error**
- Solution: Check your `.env` file has the correct `GOOGLE_API_KEY`
- Verify the API key is valid in Google Cloud Console

**3. Permission Denied on setup.sh**
- Solution: Make the script executable: `chmod +x setup.sh`

**4. Python Version Error**
- Solution: Ensure you have Python 3.8 or higher: `python --version`

### Getting Help

- Check the [ADK Documentation](https://github.com/google/adk-python)
- Review the [Contributing Guide](https://github.com/google/adk-python/blob/main/CONTRIBUTING.md)
- Open an issue in the [ADK Repository](https://github.com/google/adk-python/issues)

## ADK Best Practices Demonstrated

- **Multi-Agent Architecture**: Shows proper Agent configuration with sub-agents
- **Tool Context**: Demonstrates proper use of ToolContext for state management
- **Agent Specialization**: Each agent has a focused role and responsibility
- **Simple Design**: Clean, focused code without unnecessary complexity
- **Session Management**: Proper session creation and management in main.py
- **Environment Setup**: Complete setup scripts and documentation for easy duplication
