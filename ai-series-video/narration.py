"""Narration for each scene, split into beats.

How to make an AI-generated cinematic series, in the spirit of "The Four
Families", on a Mac Studio with an M5 Ultra and 256 GB. The script-writing
numbers were measured on this machine (analysis/measured.json); the image
and video numbers are published figures from other M5 chips, scaled, and
are labelled as estimates on screen.
"""

SLUG = "make-a-show"
CUE_VOICE = "heart"
BEAT_GAP = 0.7
KOKORO_SPEED = 0.95
SCENES = {
    "scenes_a": ["Hook", "Pipeline", "TwoKinds"],
    "scenes_b": ["Script", "Characters", "Shots"],
    "scenes_c": ["Voices", "Music", "Plan"],
}
CHAPTERS = {
    "Hook": "A show made by one person",
    "Pipeline": "Seven stages",
    "TwoKinds": "Two kinds of work",
    "Script": "Writing: fully local",
    "Characters": "Characters and key frames",
    "Shots": "Moving shots: the hard part",
    "Voices": "Voices and lip sync",
    "Music": "Music and the edit",
    "Plan": "A weekly plan",
}
PRONOUNCE = {
    "LoRA": "lˈɔɹə",
    "LoRAs": "lˈɔɹəz",
    "Wan": "wˈɑn",
    "Veo": "vˈAO",
    "Suno": "sˈunO",
    "ffmpeg": "ˌɛfˌɛfˈɛmpˌɛɡ",
}

NARRATION = {
    "Hook": [
        "Every week, an independent creator puts out a new eleven-minute "
        "episode of a show called The Four Families. It's a mob drama. The "
        "families are the four teams of football's NFC North, played by their "
        "mascots: a bear in a pinstripe suit, a lion in overalls, sitting "
        "down to Thanksgiving dinner.",
        "There's dialogue, a theme song, slow push-ins by candlelight. And the "
        "description says how it's made: original writing, fictional "
        "characters, and AI-generated cinematography.",
        "So: could you make something like that on the computer on your "
        "desk? This one is a Mac Studio with an M5 Ultra and two hundred "
        "fifty-six gigabytes of memory. That's a lot of machine.",
        "The answer is: almost all of it, yes. One stage is the exception, "
        "and the reason why tells you how to plan the whole production.",
    ],
    "Pipeline": [
        "Start with what an episode is made of. Seven stages. A script. "
        "Characters, and a key frame for every shot. The shots themselves, "
        "as moving video. Voices for the dialogue. Lip sync, so mouths match "
        "the words. Music. And an edit that puts it all together.",
        "Now count. Eleven minutes is six hundred sixty seconds. Cinematic "
        "cutting runs about four seconds a shot, so an episode is roughly "
        "one hundred sixty shots.",
        "And you won't keep the first take. AI video wanders: a paw grows a "
        "sixth finger, a face drifts off-model. Say you generate three takes "
        "for every shot you keep.",
        "That's about five hundred clips, and over half an hour of generated "
        "video, every week. Hold on to that number. It's what decides "
        "everything else.",
    ],
    "TwoKinds": [
        "The models behind these stages do two very different kinds of work, "
        "and this machine is very good at one of them.",
        "A language model writes one token at a time. For each token, it reads "
        "its weights from memory and does very little arithmetic with each "
        "one. So its speed is set by memory: how big a model fits, and how "
        "fast the weights can be read.",
        "That's where two hundred fifty-six gigabytes shines. I ran a model "
        "that takes up one hundred fifty-nine gigabytes, more than any single "
        "consumer graphics card holds by a wide margin, and it wrote at about "
        "fifty-seven tokens per second.",
        "Image and video models are different. A diffusion model starts from "
        "noise and cleans it up over many steps. Each step runs the whole "
        "network over every patch of every frame, tens of thousands of "
        "patches at once. Every weight it reads gets used thousands of times. "
        "Now the limit is arithmetic.",
        "And on raw arithmetic, the Mac is not the biggest machine around. "
        "Apple doesn't publish the figure, but estimates put this chip at "
        "roughly half an RTX fifty-ninety, and around a tenth of a data-center "
        "H one hundred. Memory is this machine's strength. Arithmetic is "
        "where it's merely good.",
    ],
    "Script": [
        "So let's go stage by stage, starting with the easy win: writing.",
        "I asked the local model for a sixty-second cold open: an original "
        "family of animals, a walrus, an otter and a heron, at a winter "
        "dinner, written as a shot list ready for a video model. It thought "
        "for about five thousand tokens, then wrote fourteen shots. A minute "
        "and a half, start to finish, with nothing leaving the machine.",
        "The real trick for a series is a story bible. One document that "
        "describes every character's look, clothes and voice, and every "
        "location, in the exact words you'll reuse in every image prompt. "
        "Consistency starts in the text.",
        "And this is where a coding agent like Claude Code earns its keep. "
        "It turns the shot list into files: one prompt per shot, named by "
        "episode, scene and take, and the scripts that queue them up "
        "overnight. That's how this video was made, too.",
    ],
    "Characters": [
        "Next, the cast. Before you animate anything, you make a still key "
        "frame for every shot. Stills are cheap, and the video model will "
        "animate whatever you hand it, so get the picture right first.",
        "Open image models run well on Apple silicon: FLUX two, Qwen Image, "
        "Z Image Turbo, through apps like Draw Things, or Python tools built "
        "on Apple's MLX. Expect seconds to tens of seconds per image.",
        "The hard part is keeping a character the same from shot to shot. "
        "There are two tools for that. Edit models take a reference picture "
        "of your bear and put him in a new scene. And for the main cast, you "
        "train a small add-on called a LoRA on twenty or so pictures of each "
        "character, so the model learns exactly who he is.",
        "Read the licences, though. Some of these models are free for any "
        "use. Others are non-commercial only, and that matters the day a show "
        "starts earning money.",
    ],
    "Shots": [
        "Now the hard part: turning key frames into moving shots. The leading "
        "open models are Wan two point two and LTX two point three, and both "
        "run on a Mac.",
        "But remember: this is arithmetic. Published runs on the smaller M5 "
        "chips put LTX at about thirty seconds of compute for each second of "
        "video, at a modest resolution. Wan's big model took about two "
        "minutes per second of video, at an even smaller size.",
        "I haven't timed them on this machine yet. Scale those runs up by "
        "the Ultra's extra GPU cores, which is optimistic, and multiply by "
        "the half hour of video an episode needs.",
        "With LTX, that's about five hours: an overnight job. With Wan, "
        "around two days. And at a full seven-twenty p, Wan would take "
        "five or six times longer still. More than a week, for a show "
        "that comes out weekly.",
        "So the practical answer is a split. Draft every shot locally, "
        "overnight, for free, and pick the takes that work. Then send the "
        "hero shots, the close-ups and the big moments, to a cloud model "
        "like Veo, Kling or Seedance, which runs on data-center hardware "
        "and finishes in minutes.",
        "Your key frames, prompts and story bible all carry over, so the "
        "local drafts aren't wasted work. They're the storyboard.",
    ],
    "Voices": [
        "Voices are the opposite story. Speech models are small, and fast. "
        "The voice you're hearing right now is Kokoro, an open model with "
        "eighty-two million parameters, running on this Mac. It read this "
        "whole nine-minute script in about twenty-four seconds.",
        "But Kokoro has a fixed set of voices and can't imitate a new one. A "
        "cast of characters needs voices you design, with emotion: a gravelly "
        "patriarch, a nervous lawyer. Open models that clone a voice from a "
        "short sample, like Index TTS two or Qwen three TTS, also run "
        "locally. ElevenLabs is the cloud alternative.",
        "Lip sync is the catch. The open lip-sync models, like Infinite Talk, "
        "are built on top of video models, so they cost what video costs. "
        "And there's little evidence yet of them running well on a Mac.",
        "So lip sync goes in the cloud column too, with services like Hedra "
        "or sync dot so, at around ten cents per second of footage. Or you "
        "direct around it: lots of over-the-shoulder shots and reaction "
        "shots, where nobody's mouth needs to match.",
    ],
    "Music": [
        "A theme song with vocals is now a local job as well. Open music "
        "models like ACE-Step can write and sing a full song, and ACE-Step "
        "ships a launcher for Apple silicon. Suno is the cloud option, but "
        "since its licensing deals, downloads come with plan limits.",
        "And the edit stays at home. DaVinci Resolve runs natively on Apple "
        "silicon, and ffmpeg stitches clips, audio and titles from a script, "
        "which is exactly what an agent is good at driving.",
        "One more thing to check: The Four Families plays off real football "
        "teams, and says plainly that it isn't affiliated with the league. "
        "Your own show is safer with characters you invent.",
    ],
    "Plan": [
        "So here's the split. On this Mac: the script, the story bible, the "
        "key frames, draft video, voices, music and the edit. In the cloud: "
        "the hero shots and the lip sync.",
        "And here's a week. Monday, write the episode and its shot list with "
        "the local model. Tuesday, generate key frames, and fix every "
        "character who's drifted. Tuesday night through Thursday, the Mac "
        "renders drafts while you sleep.",
        "Friday, pick takes, send the hero shots and talking close-ups to "
        "the cloud, and record the voices. The weekend is the edit.",
        "The reason it splits that way is the one rule from earlier. Text "
        "and speech are limited by memory, and this machine has plenty. "
        "Video is limited by arithmetic, and that's where you rent help.",
    ],
}
