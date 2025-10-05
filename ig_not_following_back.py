#!/usr/bin/env python3
"""
Instagram Not Following Back Analyzer

Analyzes your local Instagram "Download Your Information" JSON export
to find accounts you follow that don't follow you back.

Usage:
    python3 ig_not_following_back.py /path/to/extracted_export
    python3 ig_not_following_back.py /path/to/extracted_export --out results.csv --print-limit 50

Requirements:
    - Python 3.10+
    - Standard library only (no external dependencies)
    - Instagram data export in JSON format

Author: Senior Python Engineer
"""

import argparse
import csv
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


class InstagramUser:
    """Represents an Instagram user with profile information."""
    
    def __init__(self, username: str, profile_url: str, followed_at_ts: Optional[int] = None):
        self.username = username
        self.profile_url = profile_url
        self.followed_at_ts = followed_at_ts
    
    def followed_at_iso(self) -> str:
        """Convert Unix timestamp to ISO 8601 UTC format."""
        if self.followed_at_ts is None:
            return ""
        dt = datetime.fromtimestamp(self.followed_at_ts, tz=timezone.utc)
        return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    
    def followed_at_display(self) -> str:
        """Format followed_at date for display (YYYY-MM-DD or 'Unknown')."""
        if self.followed_at_ts is None:
            return "Unknown"
        dt = datetime.fromtimestamp(self.followed_at_ts, tz=timezone.utc)
        return dt.strftime("%Y-%m-%d")
    
    def __repr__(self) -> str:
        return f"InstagramUser({self.username}, {self.followed_at_display()})"


def normalize_username(username: str) -> Optional[str]:
    """
    Normalize Instagram username: lowercase, strip @ and trailing slashes.
    
    Args:
        username: Raw username string
        
    Returns:
        Normalized username or None if invalid
    """
    if not username:
        return None
    
    # Remove @ prefix and trailing slashes
    username = username.strip().lstrip('@').rstrip('/')
    
    # Convert to lowercase for case-insensitive comparison
    username = username.lower()
    
    # Validate against Instagram username rules: alphanumeric, dots, underscores
    if not re.match(r'^[a-z0-9._]+$', username):
        return None
    
    return username


def extract_username_from_href(href: str) -> Optional[str]:
    """
    Extract and normalize username from Instagram profile URL.
    
    Args:
        href: Instagram profile URL
        
    Returns:
        Normalized username or None if extraction fails
    """
    if not href:
        return None
    
    # Match patterns like:
    # - https://www.instagram.com/username/
    # - https://www.instagram.com/_u/username (newer export format)
    # - /username/
    match = re.search(r'instagram\.com/(?:_u/)?([^/?\s]+)', href)
    if match:
        return normalize_username(match.group(1))
    
    return None


def extract_user_from_record(record: dict) -> Optional[Tuple[str, str, Optional[int]]]:
    """
    Extract user information from a single record.
    
    Args:
        record: JSON record from followers/following file
        
    Returns:
        Tuple of (username, profile_url, timestamp) or None if extraction fails
    """
    # Most common format: string_list_data array
    if 'string_list_data' in record:
        data_list = record['string_list_data']
        if not isinstance(data_list, list) or not data_list:
            return None
        
        # Use first entry in string_list_data
        entry = data_list[0]
        if not isinstance(entry, dict):
            return None
        
        username = None
        profile_url = entry.get('href', '')
        timestamp = entry.get('timestamp')
        
        # Try to get username from value field first
        if 'value' in entry and entry['value']:
            username = normalize_username(entry['value'])
        
        # Check if parent record has 'title' field (common in newer exports)
        if not username and 'title' in record and record['title']:
            username = normalize_username(record['title'])
        
        # Fallback: extract from href if value/title is missing or invalid
        if not username and profile_url:
            username = extract_username_from_href(profile_url)
        
        if not username:
            return None
        
        # Ensure profile_url is properly formatted
        if profile_url and not profile_url.startswith('http'):
            profile_url = f"https://www.instagram.com/{username}/"
        elif not profile_url:
            profile_url = f"https://www.instagram.com/{username}/"
        
        return (username, profile_url, timestamp)
    
    # Alternative format: direct keys
    username = None
    profile_url = ''
    timestamp = None
    
    if 'username' in record:
        username = normalize_username(record['username'])
    elif 'value' in record:
        username = normalize_username(record['value'])
    elif 'title' in record:
        username = normalize_username(record['title'])
    
    if 'href' in record:
        profile_url = record['href']
        if not username:
            username = extract_username_from_href(profile_url)
    
    if 'timestamp' in record:
        timestamp = record['timestamp']
    
    if not username:
        return None
    
    if not profile_url or not profile_url.startswith('http'):
        profile_url = f"https://www.instagram.com/{username}/"
    
    return (username, profile_url, timestamp)


def safe_load_json(file_path: Path) -> Optional[dict | list]:
    """
    Safely load JSON file with error handling.
    
    Args:
        file_path: Path to JSON file
        
    Returns:
        Parsed JSON data or None if loading fails
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"⚠️  Warning: Failed to parse JSON in {file_path.name}: {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"⚠️  Warning: Failed to read {file_path.name}: {e}", file=sys.stderr)
        return None


def parse_records(file_path: Path) -> List[Tuple[str, str, Optional[int]]]:
    """
    Parse Instagram JSON file and extract user records.
    
    Args:
        file_path: Path to JSON file
        
    Returns:
        List of tuples: (username, profile_url, timestamp)
    """
    data = safe_load_json(file_path)
    if data is None:
        return []
    
    records = []
    skipped_count = 0
    
    # Handle different JSON structures
    items_to_process = []
    
    if isinstance(data, list):
        items_to_process = data
    elif isinstance(data, dict):
        # Try common key names
        for key in ['relationships_following', 'relationships_followers', 
                    'following', 'followers']:
            if key in data:
                items_to_process = data[key]
                break
    
    # Extract users from items
    for item in items_to_process:
        if not isinstance(item, dict):
            skipped_count += 1
            continue
        
        user_data = extract_user_from_record(item)
        if user_data:
            records.append(user_data)
        else:
            skipped_count += 1
    
    if skipped_count > 0:
        print(f"   ⚠️  Skipped {skipped_count} invalid record(s) in {file_path.name}", file=sys.stderr)
    
    return records


def find_json_files(base_path: Path) -> Dict[str, List[Path]]:
    """
    Recursively find followers and following JSON files in the export.
    
    Args:
        base_path: Root path of Instagram data export
        
    Returns:
        Dictionary with 'followers' and 'following' keys containing file paths
    """
    # Files to exclude (not relevant for our analysis)
    exclude_patterns = [
        'pending_follow_requests',
        'requested',
        'following_hashtags',
        'blocked',
        'restrict',
        'close_friends',
        'hidden_words',
        'muted',
        'favorites',
        'hide_story_from',
        'recently_unfollowed',
    ]
    
    followers_files = []
    following_files = []
    
    # Recursively search for JSON files
    for json_file in base_path.rglob('*.json'):
        file_name_lower = json_file.name.lower()
        
        # Check if file should be excluded
        if any(pattern in file_name_lower for pattern in exclude_patterns):
            continue
        
        # Categorize followers and following files
        if 'follower' in file_name_lower and 'following' not in file_name_lower:
            followers_files.append(json_file)
        elif 'following' in file_name_lower and 'follower' not in file_name_lower:
            following_files.append(json_file)
    
    return {
        'followers': sorted(followers_files),
        'following': sorted(following_files)
    }


def build_following_map(following_files: List[Path]) -> Dict[str, InstagramUser]:
    """
    Build a map of users you follow.
    
    Args:
        following_files: List of JSON files containing following data
        
    Returns:
        Dictionary mapping username to InstagramUser object
    """
    following_map: Dict[str, InstagramUser] = {}
    
    for file_path in following_files:
        print(f"📖 Reading following data from: {file_path.name}")
        records = parse_records(file_path)
        
        for username, profile_url, timestamp in records:
            # Keep earliest timestamp if duplicate exists
            if username in following_map:
                existing_ts = following_map[username].followed_at_ts
                if existing_ts is None or (timestamp is not None and timestamp < existing_ts):
                    following_map[username] = InstagramUser(username, profile_url, timestamp)
            else:
                following_map[username] = InstagramUser(username, profile_url, timestamp)
    
    return following_map


def build_followers_set(followers_files: List[Path]) -> Set[str]:
    """
    Build a set of usernames who follow you.
    
    Args:
        followers_files: List of JSON files containing followers data
        
    Returns:
        Set of follower usernames
    """
    followers_set: Set[str] = set()
    
    for file_path in followers_files:
        print(f"📖 Reading followers data from: {file_path.name}")
        records = parse_records(file_path)
        
        for username, _, _ in records:
            followers_set.add(username)
    
    return followers_set


def write_csv(users: List[InstagramUser], output_path: Path) -> bool:
    """
    Write not-following-back users to CSV file.
    
    Args:
        users: List of InstagramUser objects
        output_path: Path to output CSV file
        
    Returns:
        True if successful, False otherwise
    """
    try:
        with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['username', 'profile_url', 'followed_at'])
            
            for user in users:
                writer.writerow([
                    user.username,
                    user.profile_url,
                    user.followed_at_iso()
                ])
        
        return True
    except Exception as e:
        print(f"\n❌ Error: Failed to write CSV file: {e}", file=sys.stderr)
        return False


def print_results(
    total_following: int,
    total_followers: int,
    not_following_back: List[InstagramUser],
    print_limit: Optional[int] = None
) -> None:
    """
    Print analysis results to console.
    
    Args:
        total_following: Total number of accounts you follow
        total_followers: Total number of your followers
        not_following_back: List of users who don't follow back
        print_limit: Maximum number of users to print (None = print all)
    """
    print("\n" + "=" * 70)
    print("📊 INSTAGRAM FOLLOW-BACK ANALYSIS")
    print("=" * 70)
    print(f"\n✅ Total accounts you follow: {total_following}")
    print(f"✅ Total followers: {total_followers}")
    print(f"⚠️  Not following you back: {len(not_following_back)}")
    
    if not not_following_back:
        print("\n🎉 Great news! Everyone you follow also follows you back!")
        return
    
    print("\n" + "-" * 70)
    print("ACCOUNTS NOT FOLLOWING YOU BACK")
    print("-" * 70)
    print(f"{'#':<5} {'Username':<25} {'Followed At':<15} {'Profile URL'}")
    print("-" * 70)
    
    display_count = len(not_following_back) if print_limit is None else min(print_limit, len(not_following_back))
    
    for idx, user in enumerate(not_following_back[:display_count], start=1):
        username_display = user.username[:24] if len(user.username) <= 25 else user.username[:21] + "..."
        print(f"{idx:<5} {username_display:<25} {user.followed_at_display():<15} {user.profile_url}")
    
    if print_limit and len(not_following_back) > print_limit:
        remaining = len(not_following_back) - print_limit
        print(f"\n... and {remaining} more (see CSV for complete list)")
    
    print("-" * 70)


def main() -> int:
    """
    Main entry point for the script.
    
    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    parser = argparse.ArgumentParser(
        description="Find Instagram accounts you follow who don't follow you back",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 ig_not_following_back.py /path/to/instagram_export
  python3 ig_not_following_back.py ~/Downloads/instagram_export --out results.csv
  python3 ig_not_following_back.py ./export --print-limit 50

How to get your Instagram data:
  1. Instagram app/web → Settings → Accounts Center
  2. Your information and permissions → Download your information
  3. Some of your information → Connections → JSON format
  4. Request download → Wait for email → Download and extract
        """
    )
    
    parser.add_argument(
        'export_path',
        type=str,
        help='Path to extracted Instagram data export folder'
    )
    
    parser.add_argument(
        '--out',
        type=str,
        default='not_following_back.csv',
        help='Output CSV file path (default: ./not_following_back.csv)'
    )
    
    parser.add_argument(
        '--print-limit',
        type=int,
        default=None,
        metavar='N',
        help='Limit number of users to print to console (default: print all)'
    )
    
    args = parser.parse_args()
    
    # Validate export path
    export_path = Path(args.export_path).expanduser().resolve()
    if not export_path.exists():
        print(f"❌ Error: Path does not exist: {export_path}", file=sys.stderr)
        print("\nUsage: python3 ig_not_following_back.py /path/to/instagram_export", file=sys.stderr)
        return 1
    
    if not export_path.is_dir():
        print(f"❌ Error: Path is not a directory: {export_path}", file=sys.stderr)
        return 1
    
    print(f"🔍 Searching for Instagram data in: {export_path}")
    print()
    
    # Find JSON files
    json_files = find_json_files(export_path)
    
    if not json_files['followers'] and not json_files['following']:
        print("❌ Error: No followers or following JSON files found!", file=sys.stderr)
        print("\nExpected location: connections/followers_and_following/", file=sys.stderr)
        print("Files should be named like: followers_1.json, following.json, etc.", file=sys.stderr)
        print("\nMake sure you've extracted the Instagram data export correctly.", file=sys.stderr)
        return 1
    
    print(f"✅ Found {len(json_files['followers'])} followers file(s)")
    print(f"✅ Found {len(json_files['following'])} following file(s)")
    print()
    
    # Build following map
    print("📊 Building following list...")
    following_map = build_following_map(json_files['following'])
    print(f"✅ Processed {len(following_map)} accounts you follow")
    print()
    
    # Build followers set
    print("📊 Building followers list...")
    followers_set = build_followers_set(json_files['followers'])
    print(f"✅ Processed {len(followers_set)} followers")
    print()
    
    # Calculate not following back
    print("🔍 Analyzing follow-back status...")
    not_following_back_users = [
        user for username, user in following_map.items()
        if username not in followers_set
    ]
    
    # Sort: by timestamp ascending (None at end), then by username
    not_following_back_users.sort(
        key=lambda u: (
            u.followed_at_ts is None,  # None values go to end
            u.followed_at_ts if u.followed_at_ts is not None else 0,
            u.username
        )
    )
    
    # Print results
    print_results(
        total_following=len(following_map),
        total_followers=len(followers_set),
        not_following_back=not_following_back_users,
        print_limit=args.print_limit
    )
    
    # Write CSV
    output_path = Path(args.out).expanduser().resolve()
    print(f"\n💾 Writing results to: {output_path}")
    
    if write_csv(not_following_back_users, output_path):
        print(f"✅ Successfully saved {len(not_following_back_users)} records to CSV")
        print(f"\n📁 Output file: {output_path}")
        return 0
    else:
        return 1


if __name__ == '__main__':
    sys.exit(main())
