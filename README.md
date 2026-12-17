# last.fm Widget for Discord Profiles 
A python script that pulls your last.fm stats and pushes them into a Discord Profile Widget. 

![A screenshot of a Discord Profile, showing the last.fm stats widget](src/main/image-0.png)

# How it works
The way the script works is that it grabs the latest data from your last.fm account, puts them in a list with a unique `type`, `name`, and `value` assigned to each one, then pushes it to Discord's backend for *your* account. Discord reads each item by its `name`, updates the matching field, and displays it on your widget. This happens in a loop every 30 seconds.
# Setting up
## Disclaimer
‼️ Before starting, note that this feature is still **experimental**, and no official documentation is available about it. Everything you see here is knowledge I've researched myself from various communities. Things can and probably will change in the future, and may even stop working in the future, with or without notice. ‼️
⚠️ This guide also assumes you know the basics of Python, installing the required libraries for it, which are Requests and discord.py, and also knowledge about the Discord Developer Portal. ⚠️  
## Update - 17/12 
Discord had announced a while ago that they'll be ending development of custom widgets. For me personally, custom widgets have still been working so it's unsure when they'll stop working completely.
Last.fm now requires pro to access API keys. Either pay for the subscription yourself, or borrow a key from a friend with pro.
## Download the required scripts
Install the exchange.py script ( a script that enables authentication between an app and someone's account ) and fm.py ( the main script that'll update your last.fm widget ) at the top of this GitHub repo. You can clone it, install it in a zip or simply install the scripts alone. Open them in any text editor and we'll come back to them later.
## Getting the required keys
You need to obtain an API key from last.fm. You can do so from [this link](https://www.last.fm/api/account/create). You do not need to fill in all the fields.
After submitting, you will be redirected to your API account page, where you will see your currently valid API keys, including the one you made. Copy it and keep it for later.

![A screenshot of the last.fm API account page, showing a censored API key](src/main/image.png)

Next, make a discord application. Go to the [Discord Developer Portal](https://discord.com/developers/applications/), login with your Discord account, then click on "New Application". Give your app a name, but do know the name will determine what it says on the top left of the widget.

![A snippet of the Discord Developer Portal, highlighting the "New Application" button](src/main/image-1.png)

After creating your app, you will need to get 3 different keys.

1. The bot token - Go to the bot page, and press the "Reset Token" button under "Token". You can only view it once, so make sure you copy it.
![A snippet of the bot page, highlighting the "Reset Token" button](src/main/image-3.png)

2. Client Secret - It's located in the OAuth2 page and similar to the bot token, press the "Reset Secret" button and copy it as you can only view it once.

3. Client ID - This is the unique ID of your app. You can access it at any time in the OAuth2 or General Information page.
![A snipper of the OAuth2 page, highlighting the "Reset Secret" button, and also showing the client ID.](src/main/image-11.png) 

### Do not share your token or client secret with anyone. They are kept hidden for a reason.

## Enabling the Social SDK
To be able to authenticate your app with your account with the required scopes, you must first go to the "Social SDK" page, under "Games", and fill in the required information. You can type in whatever, Discord does not care ( as of yet ) and you don't have to fill in all the fields.
![A screenshot of the Social SDK page.](src/main/image-12.png)
## Authenticating your app with your account
Now we can move on to setting up an OAuth2 link to authorize the app with your account. 

On the OAuth2 tab, under "Redirects" type in `https://discord.com` and then save your changes. <br>
Then check `openid` and `sdk.social_layer` under the URL generator. <br>
Select the redirect URI you inputted before, and then copy the generated URL at the bottom of the page
![A screenshot of the Redirects and URL Generator.](src/main/image-7.png)

After authorizing, copy the code that appears after `?code=` ( be aware this code is only valid for about a minute )

![A URL, with the highlighted part being the code required for authentication](src/main/image-6.png)

Open `exchange.py` in any text editor, and paste this snippet
```python
CLIENT_SECRET = ''
CLIENT_ID = ''
CODE = ''
```
with the variables being filled in respectively. Then run the script in any terminal (cmd, powershell, VSC, etc.).

It will output many different tokens, which you can simply ignore for now. The important part is that this exchange activated the needed grants on Discord's backend for your app.
## Setting up the widget
Now we move onto setting up displaying the data on the widget. Again, the widget feature is still **experimental**, so it is currently hidden in the developer portal. You can activate it by running a script in the DevTools console. I won't be providing it here, as you can find it on plenty of other sites.

After activating it, you'll be met with this screen. On the left-hand side, you can choose the design you want. After selecting one, it will then reveal a "Content" tab. 
![A screenshot of the experimental Widgets page on the Discord Developer Portal](src/main/image-8.png)

This is where you will fill in all the data fields with each `name` identifier from the script.
Under the `push_widget_data` function, the names I put are:
`now_playing`, `artist`, `album`, `weekly_scrobbles`, `top_artist`, `top_album`, `scrobbles`, `artist_scrobbles`, `album_scrobbles` & `cover`. You can modify these freely, but make sure that the name in the data field on the widget editor matches a name in the function.  

![A snippet of the Content editor, with text saying "name identifier goes in data field"](src/main/image-9.png)

For example, I made my own arrangement like this : the image is `cover`, title is `now_playing`, subtitle 1 is `artist` & subtitle 2 is `album` on the top half. On the bottom half, I chose the stats grid, which has 6 different fields, with #1 being `scrobbles`, #2 `artist_scrobbles`, #3 `album_scrobbles`, #4 `weekly_scrobbles`, #5 `top_album` & #6 `top_artist`. Again, you can modify these in anyway you want, as long as the name and data field match.

If the validation on the bottom of the page is still asking for missing data, I usually copied it from an already filled in data field ( click on the eye dropper on the top right when you select a field ).

After filling everything in, save your changes and publish the widget ( top right of the page ). You can then safely go back.

## Adding the required variables in the script 
At last, we can now set up the connection between your last.fm account and your discord app.<br>
Open `fm.py` and paste this near the top of the script
``` python
BOT_TOKEN = ''
FM_API = ''
USERNAME = ''
APP_ID = ''
USER_ID = ''
```
with all the variables filled in respectively :
- `BOT_TOKEN` is the token you obtained from the Developer Portal
- `FM_API` is the API key you obtained from last.fm
- `USERNAME` is your last.fm username
- `APP_ID` is the ID of your discord app
- `USER_ID` is the ID of your discord account

Now, all you have to do is add the widget to your profile, run the script in a terminal, and your last.fm stats should be visible on your profile!

If you want it running 24/7, you can run the script in a server you have ( local or cloud ), make it so the script runs on PC boot, etc. You're free to do whatever you want, including being able to modify the script. 
# Troubleshooting
If something is not working right, want to suggest a change or need something explained, open an issue for this repo, and I'll try and respond as soon as possible.

If you used my script in anyway, thank you. I am glad to have helped you in some way! If you're interested, I have a ko-fi where you can tip me.

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/X6X122WSN9)
