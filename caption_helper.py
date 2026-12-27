def format_caption(hook: str, body: str, hashtags: list[str]) -> str:
    tags = " ".join(f"#{tag.lstrip('#')}" for tag in hashtags)
    return f"{hook}\n\n{body}\n\n{tags}"

if __name__ == "__main__":
    sample = format_caption(
        hook="Quick tip for short-form creators",
        body="Keep your first 3 seconds clear and direct.",
        hashtags=["creators", "socialmedia", "workflow"],
    )
    print(sample)
