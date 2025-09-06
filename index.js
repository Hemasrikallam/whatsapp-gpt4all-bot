const { Client } = require('whatsapp-web.js');
const qrcode = require('qrcode-terminal');
const { execFile } = require('child_process');

const client = new Client();
const TARGET_CONTACT = "919493877779@c.us"; // Replace with your contact

client.on('qr', qr => qrcode.generate(qr, { small: true }));

client.on('ready', () => {
    console.log('✅ WhatsApp Bot + GPT4All is ready!');

   
});

client.on('message', async msg => {
    if (msg.from !== TARGET_CONTACT) return;
    console.log(`📩 Message from ${msg.from}: ${msg.body}`);

    execFile('python', ['gpt4all_bot.py', msg.body], async (error, stdout) => {
        if (error) {
            console.error("❌ GPT4All error:", error);
            await msg.reply("Sorry, I couldn’t process that 🙏");
            return;
        }
        try {
            const data = JSON.parse(stdout);
            await msg.reply(data.reply || "🤖 No reply");
        } catch (err) {
            console.error("❌ Parsing error:", err);
            await msg.reply("🤖 Error generating reply");
        }
    });
});

client.initialize();
