# D2C Brands GTM Prospects

A small GTM pipeline that enriches a list of Indian D2C brands, scores them, and sends the best leads to HubSpot and Slack. Built to learn GTM engineering, APIs and Git.

## How it works

```mermaid
flowchart LR
    A[brands.csv] --> B[Website check]
    B --> C[Contacts via Hunter.io]
    C --> D[Lead scoring]
    D --> E[results.csv]
    D -->|Hot| F[HubSpot CRM]
    D -->|Hot| G[Slack alert]
```

- **Website check:** detects the ecommerce platform and a chat widget
- **Contacts:** finds a likely decision-maker using Hunter.io
- **Scoring:** decision-maker (+2), 5+ contacts (+1), no chat widget (+1), Shopify/WooCommerce (+1). 4+ = Hot
- **Action:** Hot leads go to HubSpot and trigger a Slack alert

## Results

![Slack alert](images/slack-alert.png)
![HubSpot companies](images/hubspot-companies.png)

## Run it

```
pip install requests beautifulsoup4 python-dotenv
```
Copy `.env.example` to `.env`, add your keys, add a `brands.csv` (`brand,website,category`), then run `python main.py`.

## Limitations

- Scoring is too generous: most brands scored Hot, so the rules need tuning
- Chat widgets that load through JavaScript are missed
- Input data and results are not in the repo, since they contain real contact details