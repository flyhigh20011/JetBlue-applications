import discord
from discord.ext import commands

class ApplicationBot(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.applications = []  # List to store applications

    @commands.command(name='apply')
    async def apply(self, ctx, username: str, application_type: str, reason: str = None):
        # Add application logic
        application = {'username': username, 'status': 'pending', 'type': application_type, 'reason': reason}
        self.applications.append(application)
        await ctx.send(f'Application submitted for {username}.')

    @commands.command(name='review')
    async def review(self, ctx, username: str, status: str, reason: str = None):
        for app in self.applications:
            if app['username'] == username:
                app['status'] = status
                if status.lower() == 'denied':
                    app['reason'] = reason
                await ctx.send(f'Application for {username} has been marked as {status}.')
                return
        await ctx.send(f'No application found for {username}.')

# Main bot instantiation
bot = commands.Bot(command_prefix='!')
bot.add_cog(ApplicationBot(bot))

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')

# Start the bot with your token
# bot.run('your_token_here')

