#!/usr/bin/env python3
import sys
import subprocess
import os

def send_macos_notification():
    """Send macOS native notification (silent - no sound)"""
    try:
        # Send notification using osascript (AppleScript) - removed sound
        script = '''
        display notification "Claude Code has completed a task" with title "Claude Code" subtitle "Task Complete"
        '''
        subprocess.Popen(['osascript', '-e', script],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ macOS notification sent successfully")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"⚠️ macOS notification failed: {e}")
        try:
            # Fallback using terminal-notifier if installed (also silent)
            subprocess.run(['terminal-notifier', '-title', 'Claude Code',
                          '-subtitle', 'Task Complete',
                          '-message', 'Claude Code has completed a task'],
                          check=True, capture_output=True)
            print("✅ terminal-notifier sent successfully")
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            # Print fallback message
            print("📋 Claude Code: Task Complete")
            return False

def send_ntfy_notification():
    """Send notification via ntfy.sh (optional - for mobile notifications)"""
    try:
        # CUSTOMIZE: Replace with YOUR unique topic name
        # Subscribe to this topic in the ntfy.sh app on your phone
        topic = "claude-code-YOUR-USERNAME"  # <-- CHANGE THIS!
        message = "Task completed"
        
        result = subprocess.run([
            'curl', '-s', 
            '-d', message,
            f'ntfy.sh/{topic}'
        ], check=True, capture_output=True, text=True)
        
        print(f"✅ ntfy.sh notification sent to topic: {topic}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"⚠️ ntfy.sh notification failed: {e}")
        return False

def send_notification():
    """Send both macOS and ntfy.sh notifications"""
    print("📤 Sending notifications...")
    
    # Send macOS notification
    macos_success = send_macos_notification()
    
    # Send ntfy.sh notification
    ntfy_success = send_ntfy_notification()
    
    if not macos_success and not ntfy_success:
        print("❌ All notification methods failed")

if __name__ == "__main__":
    send_notification()