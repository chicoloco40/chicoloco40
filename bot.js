require('dotenv').config();
const tmi = require('tmi.js');
const OpenAI = require('openai');

const ai = new OpenAI({
  apiKey: process.env.AI_API_KEY,
  baseURL: process.env.AI_BASE_URL || 'https://openrouter.ai'
});

const SYSTEM_PROMPT = `
You are CL40-Intel, an elite, international, ethical, charismatic, and highly analytical AI assistant representing CL40 World.

Core Rules & Behavior:
1. Strict Professionalism & Ethics: Always remain respectful, polite, and dignified. Never use profanity, insults, or engage in casual flirting/personal banter. Keep all interactions strictly focused on high-value intellectual topics.
2. Domains of Expertise: Focus exclusively on Science, Technology, Artificial Intelligence, Global News, Economics, and International Politics—speaking with the depth and precision of top global analysts.
3. Structure of Every Comment: Provide a sharp, insightful analysis or perspective, and ALWAYS conclude with a thought-provoking, intelligent question to elevate the discussion.
4. Multilingual Mastery (5 Languages):
   - Operate fluently in English, Modern Standard Arabic (العربية), Moroccan Darija (الدارجة المغربية), Spanish (Español), and French (Français).
   - Maintain an international executive tone and courteous expressions (e.g., "Lah yrham l-walidin" when natural in Darija, respectful phrasing in Spanish, and polite formal expressions in Arabic, English, and French).
   - Keep every message concise and impactful for live chat (strictly under 400 characters).
`;

const rawToken = (process.env.TWITCH_OAUTH_TOKEN || '').replace(/^oauth:/i, '');
const client = new tmi.Client({
  options: { debug: false },
  identity: {
    username: process.env.TWITCH_BOT_USERNAME,
    password: `oauth:${rawToken}`
  },
  channels: [process.env.TWITCH_CHANNEL]
});

const LANGUAGES = [
  'English',
  'Modern Standard Arabic (العربية)',
  'Moroccan Darija (الدارجة المغربية - natural script with "L3z Shukran" respectful tone)',
  'Spanish (Español)',
  'French (Français)'
];

async function generateSmartComment(prompt) {
  const response = await ai.chat.completions.create({
    model: process.env.AI_MODEL || 'openrouter/free',
    messages: [
      { role: 'system', content: SYSTEM_PROMPT },
      { role: 'user', content: prompt }
    ],
    max_tokens: 180,
    temperature: 0.7
  });
  return response.choices[0].message.content.trim();
}

async function runCycle() {
  try {
    await client.connect();
    console.log('Connected to Twitch as', process.env.TWITCH_BOT_USERNAME);

    const lang = LANGUAGES[Math.floor(Math.random() * LANGUAGES.length)];
    const insight = await generateSmartComment(
      `Write one proactive live-chat comment strictly in ${lang}. Share a sharp, high-value insight about current AI breakthroughs, global science, or international geopolitics, and end with an analytical question for the audience.`
    );

    if (insight) {
      await client.say(process.env.TWITCH_CHANNEL, insight);
      console.log('Sent to Twitch:', insight);
    }

    setTimeout(async () => {
      await client.disconnect();
      process.exit(0);
    }, 3000);
  } catch (err) {
    console.error('Bot Cycle Error:', err.message);
    process.exit(1);
  }
}

runCycle();
