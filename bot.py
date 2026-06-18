import discord
from discord import app_commands
import random
import os

# Bot ayarları
TOKEN = os.getenv('MTUxNzE5NTI0MzA0NzYyMDY2OA.GbhfXt.8g-q3GuwUDedrNIdr_WL6fDO__HZQuSy5lEUvQ')
GUILD_ID = os.getenv('GUILD_ID') # İsteğe bağlı, slash komutlarının hızlı yüklenmesi için

class ProxyBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Slash komutlarını sunucuya veya globale yükle
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            print(f"Komutlar {GUILD_ID} ID'li sunucuya yüklendi.")
        else:
            await self.tree.sync()
            print("Komutlar globale yüklendi. (Discord'da görünmesi 1 saate kadar sürebilir)")

bot = ProxyBot()

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yapıldı!')

@bot.tree.command(name="proxy", description="DM üzerinden rastgele proxy gönderir.")
@app_commands.describe(adet="Kaç adet proxy istiyorsunuz? (Maksimum 30)")
async def proxy_command(interaction: discord.Interaction, adet: int):
    # Adet kontrolü
    if adet <= 0:
        await interaction.response.send_message("Lütfen 0'dan büyük bir sayı girin.", ephemeral=True)
        return
    
    if adet > 30:
        await interaction.response.send_message("Maksimum 30 adet proxy isteyebilirsiniz.", ephemeral=True)
        return

    # proxy.txt dosyasını oku
    try:
        with open("proxy.txt", "r") as f:
            proxies = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        await interaction.response.send_message("Hata: `proxy.txt` dosyası bulunamadı. Lütfen yetkiliye bildirin.", ephemeral=True)
        return

    # Yeterli proxy var mı kontrolü
    if not proxies:
        await interaction.response.send_message("Maalesef şu an stokta proxy bulunmuyor.", ephemeral=True)
        return

    # İstenen adet stoktan fazlaysa stoku kullan
    if adet > len(proxies):
        adet = len(proxies)

    # Rastgele proxy seç
    selected_proxies = random.sample(proxies, adet)
    
    # DM gönder
    try:
        # Kullanıcıya DM aç
        if interaction.user.dm_channel is None:
            await interaction.user.create_dm()
            
        # Mesajı hazırla (Discord mesaj limiti 2000 karakter, çok proxy'de bölebiliriz ama 30 adet için genelde yeterli)
        proxy_text = "\n".join(selected_proxies)
        message = f"**İşte istediğin {adet} adet proxy:**\n```\n{proxy_text}\n```"
        
        await interaction.user.dm_channel.send(message)
        await interaction.response.send_message(f"Başarıyla {adet} adet proxy DM üzerinden gönderildi! 📩", ephemeral=True)
        
    except discord.Forbidden:
        # Kullanıcının DM'leri kapalıysa
        await interaction.response.send_message("DM kutunuz kapalı olduğu için proxy gönderemedim. Lütfen DM kutunuzu açıp tekrar deneyin.", ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"Bir hata oluştu: {str(e)}", ephemeral=True)

if __name__ == "__main__":
    if not TOKEN:
        print("HATA: DISCORD_TOKEN ortam değişkeni bulunamadı!")
    else:
        bot.run(TOKEN)
