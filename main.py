from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

jokes = [
    "Программист ба духтур гуфт: компютерам бемор шуд!",
    "Python гуфт: ман осон ҳастам, вале хатоҳоятро мебинам.",
    "Код кор мекунад? Пас даст нарасон!",
    "Барномасоз шаб хоб надид, чун while True дошт.",
    "Debug кардан мисли детектив будан аст.",
    "Компютер ҳеҷ гоҳ дер намекунад, фақат бор мешавад.",
    "Программист қаҳва менӯшад, то код нависад.",
    "404: Шӯхӣ ёфт нашуд.",
    "Keyboard гуфт: маро камтар бизан!",
    "Mouse аз кор рафт, зеро гурба омад.",
    "Java ва Python баҳс мекарданд, RAM гиря мекард.",
    "Frontend гуфт: ҳама чиз зебо аст!",
    "Backend гуфт: ҳама чиз кор мекунад!",
    "AI гуфт: савол диҳед.",
    "Program finished successfully."
]

@app.get("/joke")
def get_joke():
    return {
        "joke": random.choice(jokes)
    }