# Focus: Reels & Shorts Blocker - legal and support pages

GitHub Pages site for **Focus** (iOS `com.nb.reelsblocker.app`). It lives in the `focus/` folder of the
`learn-bulgarian-privacy` repository. English is at the folder root; every other language has its own subfolder
with the same file names: `tr/`, `de/`, `fr/`, `es/`, `pt/` (Brazilian Portuguese), `it/`, `nl/`, `pl/`, `ja/`, `ko/`.
All pages share `style.css`.

| Page | English URL |
| --- | --- |
| Landing | https://borabafli.github.io/learn-bulgarian-privacy/focus/ |
| Privacy policy | https://borabafli.github.io/learn-bulgarian-privacy/focus/privacy-policy.html |
| Terms of use | https://borabafli.github.io/learn-bulgarian-privacy/focus/terms-of-service.html |
| Support | https://borabafli.github.io/learn-bulgarian-privacy/focus/support.html |

Other languages: insert the language folder, for example
https://borabafli.github.io/learn-bulgarian-privacy/focus/tr/privacy-policy.html

The language menu and the hreflang links of every page are generated: after adding or editing a page run
`python3 focus/tools/languages.py` (or `--check` to only check).

The privacy policy describes what the app does on the date at the top of each page: no account, no ads, no analytics,
settings, statistics and limits on the device only (AsyncStorage keys `settings.v1`, `usage.v1`, `limits.v1`,
`rules.v1`), Instagram and YouTube websites in an in-app WebKit browser with a filter script that runs on the device,
Screen Time (Family Controls) selections as opaque tokens on the device, RevenueCat for subscriptions, filter rules
built into the app, with newer ones read from `rules.json` in this folder (app 1.0.1 and later). Update every language before a version that changes any of this ships.

Contact: bora.nikolai.mindwise@gmail.com
