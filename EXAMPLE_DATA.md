# Example Instagram Data Export Structure

This folder shows what your Instagram data export should look like.

## Test the Script

If you want to test the script before using your real data, create this structure:

```
test_data/
└── connections/
    └── followers_and_following/
        ├── followers_1.json
        └── following.json
```

## Sample followers_1.json

```json
[
  {
    "string_list_data": [
      {
        "href": "https://www.instagram.com/alice_user",
        "value": "alice_user",
        "timestamp": 1609459200
      }
    ]
  },
  {
    "string_list_data": [
      {
        "href": "https://www.instagram.com/bob_smith",
        "value": "bob_smith",
        "timestamp": 1612137600
      }
    ]
  },
  {
    "string_list_data": [
      {
        "href": "https://www.instagram.com/charlie_brown",
        "value": "charlie_brown",
        "timestamp": 1614556800
      }
    ]
  }
]
```

## Sample following.json

```json
{
  "relationships_following": [
    {
      "string_list_data": [
        {
          "href": "https://www.instagram.com/alice_user",
          "value": "alice_user",
          "timestamp": 1609459200
        }
      ]
    },
    {
      "string_list_data": [
        {
          "href": "https://www.instagram.com/bob_smith",
          "value": "bob_smith",
          "timestamp": 1612137600
        }
      ]
    },
    {
      "string_list_data": [
        {
          "href": "https://www.instagram.com/celebrity_star",
          "value": "celebrity_star",
          "timestamp": 1614556800
        }
      ]
    },
    {
      "string_list_data": [
        {
          "href": "https://www.instagram.com/brand_account",
          "value": "brand_account",
          "timestamp": 1617235200
        }
      ]
    }
  ]
}
```

In this example:

- You follow: alice_user, bob_smith, celebrity_star, brand_account (4 total)
- Your followers: alice_user, bob_smith, charlie_brown (3 total)
- Not following back: celebrity_star, brand_account (2 total)

## Test Command

```bash
# Create test structure
mkdir -p test_data/connections/followers_and_following
cd test_data/connections/followers_and_following

# Create the JSON files with the content above
# Then run:
python3 ../../ig_not_following_back.py ../../test_data
```

Expected output:

```
✅ Total accounts you follow: 4
✅ Total followers: 3
⚠️  Not following you back: 2

#     Username                  Followed At     Profile URL
----------------------------------------------------------------------
1     celebrity_star           2021-03-01      https://www.instagram.com/celebrity_star
2     brand_account            2021-04-01      https://www.instagram.com/brand_account
```
