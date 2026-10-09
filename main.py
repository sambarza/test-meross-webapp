import asyncio
import os
import json
from datetime import datetime

from meross_iot.http_api import MerossHttpClient
from meross_iot.manager import MerossManager

EMAIL = os.environ.get('MEROSS_EMAIL') or "<<YOUR_EMAIL>>"
PASSWORD = os.environ.get('MEROSS_PASSWORD') or "<<YOUR_PASSWORD>>"

def format_power_history_to_json(power_history):

    formatted_history = []

    for daily_power_consumption in power_history:
        formatted_history.append({
            "date": datetime.strftime(daily_power_consumption["date"], "%d-%m-%Y"),
            "total_consumption_kwh": daily_power_consumption["total_consumption_kwh"]
        })

    return json.dumps(formatted_history, indent=4)

def sort_power_history_by_date(power_history):
    return sorted(power_history, key=lambda x: x["date"])

async def main():
    # Setup the HTTP client API from user-password
    http_api_client = await MerossHttpClient.async_from_user_password(email=EMAIL, password=PASSWORD, api_base_url="https://iot.meross.com")

    # Setup and start the device manager
    manager = MerossManager(http_client=http_api_client)
    await manager.async_init()

    # Discover devices.
    await manager.async_device_discovery()
    meross_devices = manager.find_devices()

    # Print them
    print("I've found the following devices:")
    for dev in meross_devices:
        print(f"- {dev.name} ({dev.type}): {dev.online_status}")

        await dev.async_update()

        instant_consumption = await dev.async_get_instant_metrics()
        print(f"Current consumption data: {instant_consumption}")

        # power_history = await dev.async_get_daily_power_consumption()

        # power_history = sort_power_history_by_date(power_history)

        # print(f"Power history: {power_history}")

        # with open(f"{dev.name}_power_history.json", "w") as f:
        #     f.write(format_power_history_to_json(power_history))

        hourly_consumption = await dev.async_get_hourly_power_consumption(timeout=5)
        print(f"Hourly consumption: {json.dumps(hourly_consumption, indent=4, default=str)}")

        #print(f"Turning off {dev.name}")
        #await dev.async_turn_off(channel=0)
        #print("Waiting a bit before turning it off")
        #await asyncio.sleep(5)
        #print(f"Turning on {dev.name}...")
        #await dev.async_turn_on(channel=0)

    # Close the manager and logout from http_api
    manager.close()
    await http_api_client.async_logout()

if __name__ == '__main__':

    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
    loop.stop()
