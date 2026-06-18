# Discord Proxy Bot

Bu bot, Discord üzerinden `/proxy [adet]` slash komutu kullanıldığında, kullanıcılara DM yoluyla `proxy.txt` dosyasından rastgele proxy gönderir.

## Özellikler

- Slash komutları (`/proxy`) desteği.
- Kullanıcılara DM üzerinden proxy gönderimi.
- Maksimum limit (30 adet) ve stok kontrolü.
- `proxy.txt` dosyasından rastgele okuma.

## Kurulum ve Çalıştırma

### 1. Dosyaları Hazırlama
- `proxy.txt` dosyasını açın ve içine proxylerinizi her satıra bir adet gelecek şekilde yapıştırın.

### 2. GitHub'a Yükleme
Bu klasördeki tüm dosyaları (bot.py, proxy.txt, requirements.txt, render.yaml) bir GitHub reposuna yükleyin.

### 3. Render.com Üzerinden Dağıtım (Deploy)
1. [Render.com](https://render.com)'a gidin ve giriş yapın.
2. Sağ üstten **New > Blueprint** (veya Background Worker) seçeneğine tıklayın.
3. GitHub reponuzu bağlayın.
4. Render, `render.yaml` dosyasını otomatik olarak algılayacak ve ayarları yapacaktır.
5. Dağıtım sayfasında **Environment Variables** (Ortam Değişkenleri) kısmına gelin ve şu değişkenleri ekleyin:
   - `DISCORD_TOKEN`: Discord Developer Portal'dan aldığınız bot tokeni.
   - `GUILD_ID` (İsteğe bağlı): Botu test ettiğiniz sunucunun ID'si. (Slash komutlarının anında görünmesini sağlar. Boş bırakırsanız global olarak yüklenir, bu da 1 saat kadar sürebilir.)
6. Deploy işlemini başlatın.

## Notlar
- Botun kullanıcılara DM atabilmesi için kullanıcıların sunucudan DM almaya izin vermiş olması gerekir.
- Botunuzun Discord Developer Portal'da **Message Content Intent** gibi intentlere ihtiyacı yoktur, standart intentler yeterlidir.
