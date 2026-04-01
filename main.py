from dotenv import load_dotenv
import os 
from telegram import Update
from telegram.ext import ApplicationBuilder , CommandHandler , ContextTypes
import requests
import json

load_dotenv()

coin_api= os.getenv("api-key")
bot_token = os.getenv("bot-token")
# print(bot_token)

#function to fetsh cryptocurrency data from the coingeco
def get_crypto(crypto):
    
    try :
        response = requests.get(f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids={crypto}&api_key={coin_api}")
        response.raise_for_status()
        data = response.json()
        return data 
    except requests.exceptions.RequestException as error :
        print ("an error occured ",error)

# result = get_crypto("bitcoin")
# print(result)

#function to fetch top 10 cryptocurrency from ciongecko

def get_top_cryptos():
    try:
        response = requests.get(f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=10&page=1&sparkline=false&api_key={coin_api}")
        response.raise_for_status()
        data = response.json()
        return data 
    except requests.exceptions.RequestException as error :
        print ("an error occured ",error)


def get_trending():
    try:
        response = requests.get(f"https://api.coingecko.com/api/v3/search/trending?x_cg_demo_api_key={coin_api}")
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as error :
        print("something went wrong ",error)

# result = get_trending()

# print(result)

# result = get_top_cryptos()
# print (result)

# Function to fetch on-chain DEX pool data from CoinGecko

# def get_dex_pools(query,network,include,page=1):
#     headers = {"x-cg-pro-api-key":coin_api}
#     try :
#         response = requests.get(f"https://pro-api.coingecko.com/api/v3/onchain/search/pools?query={query}&network={network}&include={include}&page={page}", headers=headers) 
#         response.raise_for_status()
#         data = response.json()
#         return data 
#     except requests.exceptions.RequestException as error :
#         print ("something went wrong :",error)

# start the bot 
async def start(update:Update , context :ContextTypes.DEFAULT_TYPE ):
    welcome_message = "Hello i am your Crypto Bot , i will provide real time data \n for any currency . type /data <crypto-name > to get started"
    await update.message.reply_text(welcome_message)



#help command 
async def help(upadte:Update,context:ContextTypes.DEFAULT_TYPE):
    help_display= """
    Here are the available commands : \n\n
    /start : to start the bot \n
    /data <currency> : to get insightfull information about the cryptocurrency\n
    /supply <currency> : to get the circulating supply and total supply of the cryptocurrency\n
    /ranks : to see the top 10 cryptocurrency\n
    /high_low <currency> : to capture the highest and the lowest moment of the currency in the day\n
    /tranding : to see the top 10 tranding currency of the day\n
    /compare <currency> <currency> to compare information about two cryptocurrency """
    
    await upadte.message.reply_text(help_display)

# Telegram command to get the data of a cryptocurrency
async def data(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try :
        crypto = update.message.text.split()[1]  # get the crypto name from the message
        try :
            data = get_crypto(crypto)
            try:
                coin = data[0]
                if coin != None:
                    await update.message.reply_text(f"- The current price of {crypto} is ${coin['current_price']}.\n - The price change in the last 24 hours is {coin['price_change_percentage_24h']}%.\n - The market cap is ${coin['market_cap']}.\n - The total volume in the last 24 hours is ${coin['total_volume']}.")
                else:
                    await update.message.reply_text(f"Sorry, I could not fetch the data for {crypto}. Please check the cryptocurrency name and try again.")
            except :
                await update.message.reply_text(f"Could not find cryptocurrency {crypto}. Please check the name and it's spelling and try again.")
        except :
            await update.message.reply_text("Something went wrong fetching data. Please try again.")
    except :
        await update.message.reply_text("please provide the cryptocurrency along\n example : /data bitcoin")

# Telegram command to get the circulating supply and total supply of a cryptocurrency
async def supply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try :
        crypto = update.message.text.split()[1]
        try :  # get the crypto name from the message
            data = get_crypto(crypto)
            try :
                coin = data[0]
                if coin:
                    await update.message.reply_text(f" - The circulating supply of {crypto} is {coin['circulating_supply']},\n - the total supply is {coin['total_supply']}.")
                else:
                    await update.message.reply_text(f"Sorry, I could not fetch the data for {crypto}. Please check the cryptocurrency name and try again.")
            except :
                await update.message.reply_text(f"Could not find cryptocurrency {crypto}. Please check the name and it's spelling and try again.")
        except :
                await update.message.reply_text("Something went wrong fetching data. Please try again.")
    except :
        await update.message.reply_text("please provide the cryptocurrency along\n example : /supply bitcoin")

# Telegram command to get the top 10 cryptocurrencies
async def ranks(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try :
        coin = get_top_cryptos()
        if coin:
            message = "- Here are the top 10 cryptocurrencies:\n"
            for i, crypto in enumerate(coin, start=1):
                message += f"{i}. {crypto['name']} ({crypto['symbol'].upper()}):\n- Current price is ${crypto['current_price']}\n- Market cap is ${crypto['market_cap']}\n- Total volume in the last 24 hours is ${crypto['total_volume']}\n\n"
            await update.message.reply_text(message)
        else:
            await update.message.reply_text("Sorry, I could not fetch the data for the top 10 cryptocurrencies. Please try again later.")
    except :
        await update.message.reply_text("Something went wrong fetching data. Please try again.")
#telegram command to fetsh a high and low of the currency moments in the day 

async def high_low(update:Update , context:ContextTypes.DEFAULT_TYPE):
    try :
        crypto = update.message.text.split()[1] 
        try:
            data = get_crypto(crypto)
            try:
                coin = data[0]
                if coin:
                    await update.message.reply_text(f"- the highist price in the last 24h of {crypto} was : {coin['high_24h']}\n - the lowest price of the last 24 hours of {crypto} was : {coin['low_24h']}")
                else :
                    await update.message.reply_text("Sorry, I could not fetch the data for the top 10 cryptocurrencies. Please try again later.")
            except :
                await update.message.reply_text(f"Could not find cryptocurrency {crypto}. Please check the name and it's spelling and try again.")
        except:
            await update.message.reply_text("Something went wrong fetching data. Please try again .")
    except :
        await update.message.reply_text("please provide the cryptocurrency along\n example : /high_low bitcoin")
# a command to get the tradnig coins 
async def trending(update:Update,context:ContextTypes.DEFAULT_TYPE):
    try :
        data = get_trending()
        message = "🔥 Trending Coins:\n\n"
        for coin in data["coins"]:
            name = coin["item"]["name"]
            symbol = coin["item"]["symbol"]
            price = coin["item"]["data"]["price"]
            message += f"{name} ({symbol}) - ${price}\n"
        await update.message.reply_text(message)
    except:
        await update.message.reply_text("Something went wrong fetching data. Please try again.")
#a command to compare data about tow cryptocurrency
async def compare (update : Update , context : ContextTypes.DEFAULT_TYPE):
    try :
        crypto_one = update.message.text.split()[1]
        crypto_two = update.message.text.split()[2]
        try:
            data_one = get_crypto(crypto_one)
            data_two = get_crypto(crypto_two)
            try :
                coin_one = data_one[0]
                coin_two = data_two[0]

                message = f"""
                {crypto_one.upper()} vs {crypto_two.upper()}

                {crypto_one}:
                - Price: ${coin_one['current_price']}
                - 24h Change: {coin_one['price_change_percentage_24h']}%
                - Market Cap: ${coin_one['market_cap']}

                {crypto_two}:
                - Price: ${coin_two['current_price']}
                - 24h Change: {coin_two['price_change_percentage_24h']}%
                - Market Cap: ${coin_two['market_cap']}
                """
            except :
                await update.message.reply_text(f"please check the spelling of both of {crypto_one} and/or {crypto_two} and try again")
        except :
            await update.message.reply_text("Something went wrong. Please try again.")
        await update.message.reply_text(message)
    except :
       await  update.message.reply_text("Please provide two coins. Example: /compare bitcoin ethereum")




app = ApplicationBuilder().token(bot_token).build()

app.add_handler(CommandHandler("start",start))
app.add_handler(CommandHandler("help",help))
app.add_handler(CommandHandler("data", data))
app.add_handler(CommandHandler("supply",supply))
app.add_handler(CommandHandler("ranks", ranks))
app.add_handler(CommandHandler("high_low",high_low))
app.add_handler(CommandHandler("trending",trending))
app.add_handler(CommandHandler("compare",compare))



app.run_polling()
