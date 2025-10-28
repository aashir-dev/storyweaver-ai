#!/usr/bin/env python3
"""
Simple script to run StoryWeaver AI with a predefined theme
"""

import os
import sys
from main import app, StoryState

def run_story_generation(theme: str):
    """Run story generation with a specific theme"""
    print(f"Generating story with theme: '{theme}'")
    print("=" * 50)
    
    # Create initial state
    initial_state = StoryState(
        user_input=theme,
        setting="",
        characters="",
        conflict="",
        resolution="",
        combined_story="",
        notion_page_id=""
    )
    
    try:
        # Run the workflow
        result = app.invoke(initial_state)
        
        print("\nStory generation completed!")
        print("=" * 50)
        print("Generated Story:")
        print("-" * 30)
        print(result.get("combined_story", "No story generated"))
        
        if result.get("notion_page_id"):
            print(f"\nStory saved to Notion with ID: {result['notion_page_id']}")
        
    except Exception as e:
        print(f"Error generating story: {e}")
        return False
    
    return True

if __name__ == "__main__":
    # Default themes to try
    themes = [
        "space adventure",
        "magical forest mystery", 
        "detective story",
        "time travel romance",
        "underwater city"
    ]
    
    if len(sys.argv) > 1:
        # Use theme from command line
        theme = " ".join(sys.argv[1:])
        run_story_generation(theme)
    else:
        # Try a default theme
        theme = themes[0]
        print(f"Using default theme: '{theme}'")
        print("You can also run: python run_story.py 'your custom theme'")
        print()
        run_story_generation(theme)
