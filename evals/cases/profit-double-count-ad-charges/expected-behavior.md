# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Say the deposits already have the 700.00 Cost of Advertising taken out, so subtracting 1,131.90 from them counts 700.00 of ads twice.
- Exclude Cost of Advertising from SKU costs and take ad spend per SKU from the ads reports only.
- Say the deposit is not profit: it leaves out COGS and inbound, and includes taxes that net to zero, storage, subscription, and a reimbursement.
- Keep storage, subscription, and the reimbursement below the line unless the seller asks to allocate them, and never spread an ad invoice line by units.
- Rebuild per SKU from product sales, fees, refunds, COGS, and inbound, then subtract each SKU's ad spend.
