# Rules for E3, version 1

Date: 2027-01-02. The veterinarian checked the four draft rules, changed one and added three, before any E3 result existed.

| Rule | IF | THEN | Veterinarian |
| --- | --- | --- | --- |
| 1 | Raised nodules can be seen | Suspected LSD | Accepted |
| 2 | No raised nodules, the skin can be seen, and the main image model does not say LSD | No visible LSD signs in the image | Changed: the draft said Healthy, but a photo cannot show that an animal is healthy |
| 3 | It cannot be told | Veterinary review | Accepted |
| 4 | No raised nodules, but the main image model says LSD | Veterinary review (the models disagree) | Accepted |
| 5 | No raised nodules, but crusting, raw ulceration or other suspicious skin lesions | Veterinary review | Added |

Rule 5 is not automatic, because no model here recognises these signs (protocol A3). It is advice for the person who uses the result.
Two more rules are about marking. Several cattle in one photo: Yes when any one clearly has nodules, No only when the skin of all of them can be seen,
Cannot tell when some are hidden. One nodule, or nodules far apart, is not a cluster. The 282 answers already given are not changed.

## How rules 1 to 4 are calculated

yes, no and cannot tell are the three chances from E2. q is the chance of LSD from the main image model (E1) of the same run. Held-out images only.

- Suspected LSD = yes
- No visible LSD signs = the smaller of no and 1 - q
- Veterinary review = the larger of cannot tell and the smaller of no and q

The result is the largest of the three. No number is tuned.

For the comparison with E2 every image needs an answer: LSD when yes is at least as large as no, otherwise not LSD. E1 is not used for this.
For the selective risk at 85% coverage, the 15% of each held-out fold with the largest lead of veterinary review over the other two are referred; E2 refers by entropy.
