#!/bin/bash
# Software Update check: system updates + latest MacBook-that-isnt release
apt_count=$(apt list --upgradable 2>/dev/null | grep -c upgradable)
sec_count=$(apt list --upgradable 2>/dev/null | grep -ci security)
repo_latest=$(curl -s https://api.github.com/repos/pratieeek/macbook-that-isnt/releases/latest | grep -o '"tag_name": "[^"]*"' | cut -d'"' -f4)
if [ "$apt_count" -gt 0 ]; then
  echo "reply|Software Update: $apt_count updates available ($sec_count security)" > ~/.jeeves-state
elif [ -n "$repo_latest" ]; then
  echo "reply|MacBook-that-isnt $repo_latest · system up to date ✓" > ~/.jeeves-state
fi
