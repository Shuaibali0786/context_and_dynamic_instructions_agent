import os 
from dotenv import load_dotenv
from agents import RunConfig, AsyncOpenAI, OpenAIChatCompletionsModel

# 1️⃣ .env file load karna
load_dotenv()

# 2️⃣ Gemini API key ko environment variable se lena
gemini_api_key = os.getenv("GEMINI_API_KEY")

# 3️⃣ Check karna agar key set nahi hai to error throw kar do
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

# 4️⃣ AsyncOpenAI client create karna
# Ye external client hai jo Gemini API ko call karega
external = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",  # Gemini endpoint
)

# 5️⃣ Model create karna using OpenAIChatCompletionsModel
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",   # Gemini model name
    openai_client=external       # Client ko link karna
)

# 6️⃣ RunConfig create karna
# Ye configuration agent ko batata hai ki kaunsa model use kare, provider kaunsa hai, tracing on/off
config = RunConfig(
    model=model,
    model_provider=external,
    tracing_disabled=True   # Tracing disable, verbose logs nahi chahiye
)
