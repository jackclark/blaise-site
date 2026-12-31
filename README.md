# blaisebrogan.com

This repo is the master copy. To publish: commit, then in cPanel > Git Version Control press Update from Remote and Deploy HEAD Commit.

- `index.html` is the joke page. It self-destructs at 2027-01-01 00:00 UTC, shows a sticker countdown for an hour, then sends everyone to `/gallery/` from 01:00 UTC.
- `gallery/` and `reviews/` are built by `python3 tools/build_pages.py`. Before 01:00 UTC they send visitors back to the home page.
- To fill a gap in the gallery, save the picture as `gallery/photos/<slug>.jpg` (slugs are in `tools/build_pages.py`) and run the build again.

Test links: `/#boom` (self-destruct now), `/#launch` (countdown hour), `/#final` (last 15 seconds), `/gallery/#preview`, `/reviews/#preview`.

## Review form

`send.php` handles the review form (same method as theodeblic.fr: own-domain check, hidden spam trap, 5 per hour per visitor, a log without message text). It is the only PHP file `.htaccess` lets run. The destination address is not in this repo: it lives in `~/.blaisebrogan-mail.php` on the server (`<?php return ['to' => 'blaise@blaisebrogan.com'];`), and the cPanel forwarder for blaise@blaisebrogan.com decides whose inbox it reaches. More forms can be added to `$FORMS` in `send.php`.
