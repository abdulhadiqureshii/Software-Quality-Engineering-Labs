# Lab 02 – Conclusion

**Student:** Abdul Hadi Qureshi (CSC-23F-115)

Classifying the defects showed me that severity and priority really are two different
questions. The slow login for performance_glitch_user was the clearest example: nothing
is broken, so I rated it Minor, but every user waits more than five seconds on every
login, so the business would still want it fixed soon. The 300-character name problem
was the opposite case – technically a missing check, yet nobody would rush to fix it.
I was also surprised by how much a defect's rating depends on how widely you test: my
partner logged the add-to-cart problem only for the Bolt T-Shirt, but clicking all six
products showed that four of them fail, which moved it from Major to Critical. Retesting
the checkout bug taught me that "Fixed" means nothing until the tester repeats the exact
steps and sees them pass – in my retest it was still broken, so it went to Reopened.
Writing exact steps and keeping a screenshot for every defect made the reports far more
useful than simply saying "it doesn't work".
