# Test results (fill in: request, status code, response, pass/fail)

| # | Scenario | Expected | Actual status | Pass? |
|---|----------|----------|---------------|-------|
| 1 | Register valid customer | 201; saved | | |
| 2 | Duplicate ID or mobile | 409 | | |
| 3 | Missing address / invalid mobile | 422 | | |
| 4 | Filter Italian restaurants | 102 returned | | |
| 5 | Unknown restaurant menu | 404 | | |
| 6 | Add 2 biryanis (1001) | Subtotal 440 | | |
| 7 | Add 1 Gulab Jamun (1003) | Subtotal 500 | | |
| 8 | Apply SAVE10 | Final 492.50 | | |
| 9 | Add item 2001 to same cart | 409; unchanged | | |
| 10 | Add unavailable 2003 to empty cart | 409 | | |
| 11 | Add 3001 to empty cart | 409 (closed) | | |
| 12 | Quantity 0, 11 or fractional | 422 | | |
| 13 | Add same item above total 10 | 400; unchanged | | |
| 14 | Unknown / ineligible coupon | 400 | | |
| 15 | Remove last item | Cart and coupon reset | | |
| 16 | Place order with empty cart | 400 | | |
| 17 | Valid UPI order | 201; PLACED, PAID; cart empty | | |
| 18 | Skip directly to DELIVERED | 409 | | |
| 19 | Cancel PLACED UPI order | CANCELLED, REFUNDED | | |
| 20 | Cancel PREPARING order | 409 | | |
| 21 | COD order full sequence | DELIVERED, PAID | | |
| 22 | Unknown order | 404 | | |
| 23 | Report after delivery/cancel | Only delivered revenue | | |
| 24 | Restart server | Seed restored; orders reset; log remains | | |
