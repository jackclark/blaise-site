# blaisebrogan.com

Built from the Claude artifact "Blaise Brogan" (the master copy). Don't edit files here by hand: change the artifact, rebuild, commit, then in cPanel > Git Version Control press Update from Remote and Deploy HEAD Commit.

The page self-destructs at 2027-01-01 00:00 UTC and then shows the link page. Test links: `/#boom` (self-destruct now), `/#linktree` (link page).

## Review form

`send.php` handles the review form (same method as theodeblic.fr: own-domain check, hidden spam trap, 5 per hour per visitor, a log without message text). It is the only PHP file `.htaccess` lets run. The destination address is not in this repo: it lives in `~/.blaisebrogan-mail.php` on the server (`<?php return ['to' => 'blaise@blaisebrogan.com'];`), and the cPanel forwarder for blaise@blaisebrogan.com decides whose inbox it reaches. More forms can be added to `$FORMS` in `send.php`.
