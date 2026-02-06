from discord import app_commands, Interaction

@app_commands.command(name='accepted')
async def accepted(interaction: Interaction):
    modal = MyModal()  # Presume you have a modal class defined
    await interaction.response.send_modal(modal)

@app_commands.command(name='denied')
async def denied(interaction: Interaction):
    modal = MyModal()  # Presume you have a modal class defined
    await interaction.response.send_modal(modal)

class MyModal:
    # Define the modal fields and submission logic here
    pass
