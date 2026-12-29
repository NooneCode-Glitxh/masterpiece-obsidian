---
type: guide
from: "colyseus/docs"
source: "https://github.com/colyseus/docs/blob/HEAD/pages/payments.mdx"
licence: "MIT"
trust: project docs
made: build.py
---
import { Cards, Callout } from 'nextra/components'
import { LinkExternalIcon } from '@primer/octicons-react'
import { xsolla, stripe, paddle } from '../components/icons/platforms'

# Payments

Colyseus supports integration with various payment providers for secure and scalable game monetization.

### Payment Providers

<Cards>
    <Cards.Card icon={xsolla()} title="Xsolla" href="/payments/xsolla" arrow />
    {/* <Cards.Card icon={stripe()} title="Stripe" href="/payments/stripe" arrow />
    <Cards.Card icon={paddle()} title="Paddle" href="/payments/paddle" arrow /> */}
</Cards>