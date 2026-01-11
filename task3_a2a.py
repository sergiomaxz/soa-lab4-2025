from uagents import Agent, Context, Model
import requests

class RideMsg(Model):
    text: str

# Агент 1: Виконавець
producer = Agent(name="producer_gemini", seed="recovery_seed_1")

@producer.on_message(model=RideMsg)
async def handle_msg(ctx: Context, sender: str, msg: RideMsg):
    ctx.logger.info(f"Got task: {msg.text}")
    # Кличемо наш Mock API
    requests.post("http://localhost:5000/finish", json={"ride_id": "a2a_gemini", "user_id": 55, "km": 10})
    ctx.logger.info("API Called successfully")
    await ctx.send(sender, RideMsg(text="Done by Producer!"))

# Агент 2: Замовник
consumer = Agent(name="consumer_gemini", seed="recovery_seed_2")

@consumer.on_interval(period=10.0)
async def send_msg(ctx: Context):
    ctx.logger.info("Asking producer to do work...")
    await ctx.send(producer.address, RideMsg(text="Finish the ride!"))

@consumer.on_message(model=RideMsg)
async def handle_reply(ctx: Context, sender: str, msg: RideMsg):
    ctx.logger.info(f"Response: {msg.text}")

if __name__ == "__main__":
    from uagents import Bureau
    bureau = Bureau()
    bureau.add(producer)
    bureau.add(consumer)
    bureau.run()