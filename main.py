import discord
from discord.ext import commands
from discord.ui import View, Button, Modal, TextInput
import os
from dotenv import load_dotenv

# ============================
# CONFIGURAÇÕES
# ============================
load_dotenv()
TOKEN = os.getenv("MTQyOTg4NzQ5MTkxNzIyMjAyOQ.Go85rT.vL7NwkSf47UQnKQW9GcQ_wML_ZpZdDgEEW8oPk")

# IDs de canais e cargos
CHANNEL_VERIFICACAO = 1412868446768861316
CHANNEL_INFO = 1416624596349620245
CHANNEL_AVISO = 1417000000000000000
CARGOS_IDS = [
    1410107197395832852,
    1416618342680363119,
    1410130417297657897,
    1416618922228322384,
    1416619895277224076,
    1416618695811403888,
    1410392460126847149,
    1429095807595839631
]

# Canais monitorados com mensagens automáticas a cada 5
CANAIS_MENSAGENS = {
    1411011313819320341: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nPatente Atual:\nPatente Desejada:```",
    1410343751959838742: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nData de Ausência:\nData de Retorno:\nMotivo:```",
    1417601943265874041: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nSugestão:```",
    1410389648685006998: "# SEGUIR O MODELO ABAIXO:\n\n```QRA Instrutor:\nID Instrutor:\nCurso Aplicado:\nHorário de Início:\nHorário de Término:\nAprovados:```",
    1421903294774902935: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nCurso Realizado:\nQRA Instrutor:\nFeedback Instrutor:```",
    1412874290273194015: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nCurso Desejado:\nHorário de Disponibilidade:```",
    1410139657663938572: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nPunição:\nQRA Responsável:\nID Responsável:\nProvas:```",
    1428931107218391052: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nPunição:\nQRA Responsável:\nID Responsável:\nProvas:```",
    1410139893987807294: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nPunição:\nQRA Responsável:\nID Responsável:\nProvas:```",
    1415353382796922951: "# SEGUIR O MODELO ABAIXO:\n\n```QRA:\nID:\nGuarnição Anterior:\nGuarnição Atual:```"
}

intents = discord.Intents.default()
intents.members = True
intents.messages = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)
contador_mensagens = {}

# ============================
# MODAL DE VERIFICAÇÃO
# ============================
class VerificacaoModal(Modal, title="Verificação do Jogador"):
    qra = TextInput(label="Digite seu QRA (nome no jogo)", required=True)
    identidade = TextInput(label="Digite seu ID (identidade do jogo)", required=True)
    recrutador = TextInput(label="Digite o QRA do Recrutador", required=True)
    sexo = TextInput(label="Digite o seu Sexo (Homem ou Mulher)", required=True)

    async def on_submit(self, interaction: discord.Interaction):
        guild = interaction.guild
        member = guild.get_member(interaction.user.id)
        canal_info = guild.get_channel(CHANNEL_INFO)
        canal_aviso = guild.get_channel(CHANNEL_AVISO)

        await interaction.response.defer(ephemeral=True)
        try:
            cargos = [guild.get_role(cargo_id) for cargo_id in CARGOS_IDS if guild.get_role(cargo_id)]
            await member.add_roles(*cargos)

            await canal_info.send(
                f"📝 **Nova Verificação Recebida!**\n"
                f"**Jogador:** {member.mention}\n"
                f"**QRA:** {self.qra.value}\n"
                f"**ID:** {self.identidade.value}\n"
                f"**Recrutador:** {self.recrutador.value}\n"
                f"**Sexo:** {self.sexo.value}"
            )

            await interaction.followup.send(
                "✅ Verificação concluída com sucesso! Você recebeu os cargos.",
                ephemeral=True
            )

            if canal_aviso:
                await canal_aviso.send(f"👮‍♂️ {member.mention} concluiu sua verificação com sucesso!")

        except Exception as e:
            print(f"Erro ao verificar: {e}")
            await interaction.followup.send("⚠️ Ocorreu um erro ao processar sua verificação.", ephemeral=True)

# ============================
# VIEW DO BOTÃO DE VERIFICAÇÃO
# ============================
class VerificacaoView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Verificar", style=discord.ButtonStyle.success)
    async def verificar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(VerificacaoModal())

# ============================
# EVENTOS DO BOT
# ============================
@bot.event
async def on_ready():
    print(f"🤖 {bot.user} está online e pronto!")

    canal = bot.get_channel(CHANNEL_VERIFICACAO)
    if canal:
        async for msg in canal.history(limit=5):
            if msg.author == bot.user:
                await msg.delete()

        view = VerificacaoView()
        await canal.send(
            "# VERIFICAÇÃO POLÍCIA CIVIL (MOVIMENTO RJ)\n\n"
            "Está aberto o processo de verificação oficial da Polícia Civil da cidade Movimento RJ. "
            "Todos os membros devem preencher corretamente as informações solicitadas no formulário.\n\n"
            "**Clique abaixo para começar sua verificação.**\n\n"
            "<@&1410107197395832852>",
            view=view
        )

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    canal_id = message.channel.id
    if canal_id in CANAIS_MENSAGENS:
        contador_mensagens[canal_id] = contador_mensagens.get(canal_id, 0) + 1

        if contador_mensagens[canal_id] >= 5:
            canal = bot.get_channel(canal_id)
            await canal.send(CANAIS_MENSAGENS[canal_id])
            contador_mensagens[canal_id] = 0

    await bot.process_commands(message)

bot.run("MTQyOTg4NzQ5MTkxNzIyMjAyOQ.Go85rT.vL7NwkSf47UQnKQW9GcQ_wML_ZpZdDgEEW8oPk")