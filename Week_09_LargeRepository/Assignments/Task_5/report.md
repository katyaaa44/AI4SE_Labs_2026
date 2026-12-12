# Task 5 - Results

## Answer ratings

| Setup | Q1 | Q2 | Q3 | Q4 | Average |
| --- | ---: | ---: | ---: | ---: | ---: |
| Basic | 8 | 7 | 8 | 9 | 8.00 |
| Rude | 9 | 7 | 8 | 9 | 8.25 |
| AGENTS.md | 8 | 8 | 8 | 10 | 8.50 |
| AGENTS.md + grep | 10 | 9 | 9 | 10 | 9.50 |


## Answer quality

For Question 1, all setups correctly explained the Spring injection problem. But AGENTS.md + grep also found `SpringBeanAutowiringSupport`, which was mentioned in the original answer.

For Question 2, the first three setups suggested separate tables or database schemas for each application. This is a possible solution, but the original answer used a custom `ToggleDoctrine`. The last setup also mentioned this option, so I gave it a higher rating.

For Question 3, all setups explained how to change the CSS. The last setup gave more information about different web consoles and explained why the `customCSS` parameter is not enough.

For Question 4, all setups correctly explained that `autoCreate(true)` does not create database tables. They suggested using `createSchema()`, which solves the same problem as the original answer.

## Results

| Setup | Average rating | Total tokens | Inference time |
| --- | ---: | ---: | ---: |
| Basic | 8.00 | 2,189,823 | 266.420 |
| Rude | 8.25 | 5,353,908 | 324.297 |
| AGENTS.md | 8.50 | 2,032,379 | 396.296 |
| AGENTS.md + grep | 9.50 | 2,876,380 | 356.541 |

## Comparison

The basic setup was the fastest and the answers was mostly correct. The rude setup gave more details, but it used much more tokens. I do not think this small improvement in quality is worth so many tokens.

The setup with AGENTS.md used the least tokens, but it took the most time. The files helped the assistant find the code, but reading many files may also take more time.

The best setup for answer quality was AGENTS.md + grep. It had an average rating of 9.5. It found more useful details in the source code. For example, it found the Spring injection solution from the original answer and the custom ToggleDoctrine option. It also explained the CSS problem better.

## Conclusion

For me, AGENTS.md + grep was the best setup because answer quality is more important than speed in this task. It was not the fastest and it did not use the least tokens. If I only need a quick answer, the basic setup is also a good choice.