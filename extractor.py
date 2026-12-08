"""Extract a video ID from supported YouTube URL formats without a network call."""

import argparse
import re
from urllib.parse import parse_qs, urlsplit

VIDEO_ID = re.compile(r'[A-Za-z0-9_-]{11}\Z')
YOUTUBE_HOSTS = {'youtube.com', 'www.youtube.com', 'm.youtube.com', 'music.youtube.com'}
EMBED_HOSTS = {'youtube-nocookie.com', 'www.youtube-nocookie.com'}


def extract_video_id(url):
    try:
        parsed = urlsplit(url.strip())
        host = parsed.hostname
    except ValueError as exc:
        raise ValueError('Invalid URL.') from exc
    if parsed.scheme not in ('http', 'https') or not host:
        raise ValueError('Enter an HTTP or HTTPS YouTube URL.')
    path = parsed.path.strip('/').split('/')
    if host == 'youtu.be' and len(path) == 1:
        video_id = path[0]
    elif host in YOUTUBE_HOSTS and path == ['watch']:
        values = parse_qs(parsed.query).get('v', [])
        if len(values) != 1:
            raise ValueError('The watch URL must contain one video ID.')
        video_id = values[0]
    elif host in YOUTUBE_HOSTS | EMBED_HOSTS and len(path) == 2 and path[0] in ('embed', 'shorts', 'live'):
        if host in EMBED_HOSTS and path[0] != 'embed':
            raise ValueError('Unsupported URL format.')
        video_id = path[1]
    else:
        raise ValueError('Unsupported YouTube URL format.')
    if not VIDEO_ID.fullmatch(video_id):
        raise ValueError('The video ID must contain 11 valid characters.')
    return video_id


def main():
    parser = argparse.ArgumentParser(description='Extract an ID from a YouTube video URL.')
    parser.add_argument('url', help='YouTube video URL')
    args = parser.parse_args()
    try:
        print(extract_video_id(args.url))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
