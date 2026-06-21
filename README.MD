# 🤖 Agent with Tool Calling (Gemini)

Simple agent that uses Gemini to decide which tools to call for answering user questions.

## 📋 What is an Agent?

An **agent** is an AI system that:
1. Reads your question
2. **Decides** which tools to use (you don't tell it)
3. Calls those tools
4. Gets results and decides if it needs more tools or can answer
5. Returns final answer

**vs Function:** You know exactly what to do. Agent doesn't - it figures it out.

---

## 🎯 Architecture

```
User Input: "Weather in Warsaw and convert 100 USD to PLN"
         ↓
    [Agent Loop]
         ↓
    1. Gemini reads question
    2. Decides: "I need get_weather('warsaw')"
    3. You call function
    4. Gemini reads result, decides: "I need get_exchange_rate(100, USD, PLN)"
    5. You call function
    6. Gemini reads result, decides: "I can answer now"
    7. Returns: "Weather is 22°C. 100 USD = 410 PLN"
```

---

## 🔄 Agent Loop Flow

```
START
  │
  ├─ Max times > counter? 
  │  ├─ YES → Ask user question
  │  │        ├─ Validate input
  │  │        │  ├─ YES → Enter AI loop
  │  │        │  │         ├─ Max AI calls > counter?
  │  │        │  │         │  ├─ YES → Call Gemini
  │  │        │  │         │  │         ├─ Needs tool?
  │  │        │  │         │  │         │  ├─ YES → Call tool → Loop back
  │  │        │  │         │  │         │  └─ NO → Print answer → Done
  │  │        │  │         │  │         └─ (repeat)
  │  │        │  │         │  └─ NO → Error (exceeded max calls)
  │  │        │  └─ NO → Ask again
  │  └─ NO → END
```

![alt text](Tools_flow.png)


---

## 🛠️ Tools Available

### `get_weather(location: str) → dict`
Returns weather for a location.

```python
get_weather("warsaw")
# Returns: {"location": "warsaw", "temperature": "15C", "condition": "Cloudy"}
```

### `get_exchange_rate(amount: float, _from: str, to: str) → dict`
Converts currency (demo version - returns error message).

```python
get_exchange_rate(100, "AZN", "PLN")
# Returns: {"amount": 100, "from": "AZN", "to": "PLN", "error": "..."}
```

---

## 📦 Setup

```bash
pip install google-genai
```

### Environment Variables
```bash
export GEMINI_API_KEY="your_api_key_here"
```

---

### Example Interactions

```
You: What's the weather in Warsaw?
Model requested function: get_weather with args {'location': 'warsaw'}
Answer: Weather in warsaw: {"location": "warsaw", "temperature": "15C", "condition": "Cloudy"}

You: Convert 100 AZN to PLN
Model requested function: get_exchange_rate with args {'amount': 100, '_from': 'AZN', 'to': 'PLN'}
Answer: 100 AZN is equivalent to 110.00... PLN

You: exit
Goodbye!
```

---

## 🎓 Key Concepts

### 1. **Tool Calling (Function Calling)**
Gemini doesn't actually call functions. Instead:
1. You define tools (functions with descriptions)
2. Gemini reads your question and tool definitions
3. Gemini says: "Call function X with params Y"
4. **You** call the function
5. You send result back to Gemini
6. Gemini decides: more tools? or final answer?

---


### 3. **History (contents)**
Gemini is stateless. You maintain conversation history:
```python
contents = [
    "User question: ...",
    "Model response with function_call",
    "Function result: ...",
    "Another model response",
    ...
]
```

Each turn, you append new messages so model has context.

---

## 📚 Concepts Covered

- ✅ Tool calling / Function calling
- ✅ Agent loop (while with max_steps)
- ✅ Conversation history (contents)
- ✅ Agent vs Function

---

## 🚀 Next Steps

1. Add real weather API (OpenWeather, WeatherAPI)
2. Add real currency API (ExchangeRate-API, etc.)
3. Add more tools (Google Search, Calculator, etc.)
4. Deploy with LangChain or LlamaIndex
5. Add memory (remember previous conversations)

---

## 📖 Learning Resources

- [Gemini API Docs](https://ai.google.dev)
- [Tool Calling Guide](https://ai.google.dev/gemini-2/docs/function-calling)
- [Agent Patterns](https://ai.google.dev/agents)

---

