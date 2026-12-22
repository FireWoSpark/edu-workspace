# tweety
Reverse Engineered Twitter Frontend API. (Still Maintained)

### 💖 Recommended Proxy Providers

<table>
  <tr>
    <td align="center">
      <a href="https://byteful.com/?utm_source=github&utm_medium=github-sponsor&utm_campaign=tweety_github_sponsorship" target="_blank">
        <img src="https://mahrtayyab.github.io/tweety_Byteful_Wide.png" alt="Byteful - Proud Sponsor of Tweety" width="100%" />
      </a>
    </td>
  </tr>
  <tr>
    <td>
      <h3><a href="https://byteful.com/?utm_source=github&utm_medium=github-sponsor&utm_campaign=tweety_github_sponsorship">Byteful</a> — Ethical Residential, Mobile, ISP & Datacenter Proxies (Use code TWEETY10 for 10% off)</h3>
      <p>
        Byteful supplies ethical residential, mobile, ISP, and datacenter proxies, plus scraping and AI automation tools. Use code <code>TWEETY10</code>: 10% off residential proxies.
      </p>
      <p>
        <a href="https://byteful.com/?utm_source=github&utm_medium=github-sponsor&utm_campaign=tweety_github_sponsorship">
          👉 <b>Get 10% OFF</b>
        </a>
      </p>
    </td>
  </tr>
</table>

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![PyPI version](https://img.shields.io/pypi/v/tweety-ns.svg)](https://pypi.org/project/tweety-ns/)
[![Downloads](https://static.pepy.tech/personalized-badge/tweety-ns?period=total&units=international_system&left_color=orange&right_color=blue&left_text=Downloads)](https://pepy.tech/project/tweety-ns) [![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/mahrtayyab/tweety)

## Installation: 
```bash
pip install tweety-ns
```

## Keep synced with latest fixes

##### **Pip might not be always updated , so to keep everything synced.**

```bash
pip install https://github.com/mahrtayyab/tweety/archive/main.zip --upgrade 
```

---

> [!Note]
> Login with Username and Password is no longer supported , there are many third party services which provide the paid service for logging in, but I don't recommend any.
> Login with Cookies and Auth Token is still supports

> [!Note]
> Chat with E2EE is coming soon.


## A Quick Example:
```python
    from tweety import TwitterAsync
    import asyncio
    
    async def main():
    
        app = TwitterAsync("session")  
        all_tweets = await app.get_tweets("elonmusk")
        for tweet in all_tweets:
            print(tweet)

    asyncio.run(main())
```


> [!CAUTION]
> Even Twitter Web Client has a lot of rate limits now, Abusing tweety can lead to `read_only` Twitter account.

Do check [FAQs](https://github.com/mahrtayyab/tweety/wiki/FAQs)

Full Documentation and Changelogs are [here](https://mahrtayyab.github.io/tweety_docs/)

## Support Tweety

If Tweety has saved you time, you can help me keep it up to date as X changes its API.

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/mahrtayyab)

### Crypto donations

| Asset | Network | Wallet address |
| --- | --- | --- |
| USDT | TRON (TRC20) | `TC5LcqsVFPtYPu7CLsLoj6vPfQJXx3qc3U` |
| USDT | Ethereum (ERC20) | `0x97B69c7E26593eaB2B196b0775E9a13661756C33` |
| USDT | BNB Smart Chain (BEP20) | `0x97B69c7E26593eaB2B196b0775E9a13661756C33` |
| USDC | Solana (SOL) | `2j4Z4pP4MfBr1HmjnyXoyL8oX8NUeYqtKqQwgg7b9VdN` |
| USDC | Ethereum (ERC20) | `0x97B69c7E26593eaB2B196b0775E9a13661756C33` |
| BTC | Bitcoin | `15tF7MjhFHgazVPbgJXBoHttC1ZmBjHKyA` |
| ETH | Ethereum (ERC20) | `0x97B69c7E26593eaB2B196b0775E9a13661756C33` |
| ETH | BNB Smart Chain (BEP20) | `0x97B69c7E26593eaB2B196b0775E9a13661756C33` |
