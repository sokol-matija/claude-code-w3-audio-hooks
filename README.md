# Claude Code Warcraft 3 Audio Hooks

Get notified when Claude Code finishes a task with iconic Warcraft 3 peon/worker sounds!

## What's Included

- **21 Warcraft 3 audio clips** - Random sound plays when Claude stops
- **macOS notification hook** - Native notification popup
- **Optional ntfy.sh integration** - Get notifications on your phone

## Audio Clips

Classic worker unit sounds including:
- "Work work"
- "Something need doing?"
- "Yes yes, I'm on it"
- "Work complete"
- "I should have been a farmer"
- And more!

## Installation

### 1. Copy files to Claude Code hooks directory

```bash
# Create the hooks directory if it doesn't exist
mkdir -p ~/.claude/hooks

# Copy the audio files
cp -r audio ~/.claude/hooks/

# Copy the hook scripts
cp hooks/*.py ~/.claude/hooks/
```

### 2. Configure Claude Code settings

Edit `~/.claude/settings.json` and add the hooks configuration:

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.claude/hooks/play_random_audio.py"
          },
          {
            "type": "command",
            "command": "python3 ~/.claude/hooks/macos_notification.py"
          }
        ]
      }
    ]
  }
}
```

### 3. (Optional) Set up mobile notifications with ntfy.sh

1. Install the [ntfy.sh app](https://ntfy.sh/) on your phone
2. Subscribe to a unique topic (e.g., `claude-code-yourname`)
3. Edit `~/.claude/hooks/macos_notification.py` and change the topic:

```python
topic = "claude-code-yourname"  # <-- Your unique topic
```

## How It Works

When Claude Code finishes a task (the "Stop" event):
1. A random Warcraft 3 audio clip plays using macOS `afplay`
2. A native macOS notification pops up
3. (Optional) A push notification is sent via ntfy.sh

## Customization

### Add your own sounds

Just drop `.mp3` files into `~/.claude/hooks/audio/` - the script picks randomly from all MP3 files in that folder.

### Disable features

Remove lines from the hooks config in `settings.json` to disable specific features.

## Requirements

- macOS (uses `afplay` for audio playback)
- Python 3
- Claude Code CLI

## Troubleshooting

### No sound playing?
- Check volume isn't muted
- Verify audio files exist: `ls ~/.claude/hooks/audio/`
- Check logs: `cat /tmp/play_audio_debug.log`

### Notification not appearing?
- Make sure notifications are enabled for Terminal/your terminal app in System Settings
