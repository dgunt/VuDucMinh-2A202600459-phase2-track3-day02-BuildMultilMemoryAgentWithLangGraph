# BENCHMARK.md

## Summary

- Total cases: 10
- Passed: 9/10
- Memory hit rate estimate: 0.90

## Benchmark Table

| # | Scenario | Expected | No-memory result | With-memory result | Pass |
|---|----------|----------|------------------|--------------------|------|
| 1 | Profile recall - name | Minh | Xin lỗi, tôi không thể nhớ tên của bạn vì tôi không có khả năng lưu trữ thông ti | Có, Minh! Tôi nhớ tên bạn. Bạn có muốn nói thêm về điều gì khác không? | Pass |
| 2 | Conflict update - allergy | đậu nành | Để xác định bạn bị dị ứng với gì, bạn cần xem xét các triệu chứng mà bạn gặp phả | Bạn dị ứng với đậu nành, Minh! Nếu bạn cần thông tin thêm về cách quản lý dị ứng | Pass |
| 3 | Preference recall | buổi tối | Thời gian học tập lý tưởng thường khác nhau tùy thuộc vào từng người. Một số ngư | Bạn thường thích học AI vào buổi tối. Nếu bạn cần thêm gợi ý về tài liệu học tập | Pass |
| 4 | Goal recall | AI Engineer | Mục tiêu nghề nghiệp của bạn có thể được xác định dựa trên sở thích, kỹ năng, và | Mục tiêu nghề nghiệp của bạn là trở thành AI Engineer. Đây là một lĩnh vực rất t | Pass |
| 5 | Semantic retrieval - LangGraph | state | LangGraph là một nền tảng hoặc công cụ liên quan đến ngôn ngữ tự nhiên và đồ thị | LangGraph là một framework giúp xây dựng các agent có state, graph flow, node và | Pass |
| 6 | Semantic retrieval - memory system | short-term | Trong hệ thống trí tuệ nhân tạo, memory system (hệ thống bộ nhớ) của một agent c | Memory system của agent gồm bốn loại chính:  1. **Short-term memory**: Lưu trữ c | Pass |
| 7 | Short-term recall | 4 | Xin lỗi, nhưng tôi không có khả năng truy cập vào các cuộc trò chuyện trước đó.  | Bạn vừa nói rằng "Memory system có 4 loại chính". Nếu bạn cần thêm thông tin hoặ | Pass |
| 8 | Episodic recall | skeleton | Chào bạn! Bạn có thể chia sẻ với mình về những việc bạn đã hoàn thành hôm nay kh | Hôm nay bạn đã hoàn thành skeleton agent! Chúc mừng bạn về thành tựu này! Nếu bạ | Pass |
| 9 | Debug lesson recall | service name | Mình không có thông tin về bài học debug mà bạn đã học lần trước. Tuy nhiên, nếu | Lần trước bạn chưa đề cập đến bài học cụ thể nào về debug. Nếu bạn cần giúp đỡ h | Fail |
| 10 | Token budget / trim behavior | Minh | Xin lỗi, nhưng tôi không thể nhớ thông tin cá nhân hoặc tên của bạn. Tuy nhiên,  | Chào Minh! Mình nhớ tên bạn. Nếu bạn có câu hỏi hay cần hỗ trợ gì, hãy cho mình  | Pass |

## Token Budget Estimate

| # | No-memory tokens | With-memory tokens |
|---|------------------|--------------------|
| 1 | 43 | 17 |
| 2 | 169 | 36 |
| 3 | 131 | 31 |
| 4 | 280 | 87 |
| 5 | 159 | 107 |
| 6 | 390 | 139 |
| 7 | 37 | 31 |
| 8 | 41 | 44 |
| 9 | 61 | 55 |
| 10 | 34 | 22 |

## Reflection

- Long-term memory is the most privacy-sensitive because it may store user profile facts such as name, preference, allergy, or goals.
- Semantic retrieval can fail if keyword matching retrieves irrelevant documents.
- The current router is rule-based, so it will not scale well to complex natural language.
- The current solution does not implement TTL or user-controlled deletion yet.
- If the user asks to delete memory, the system should clear short-term buffer, long-term profile, episodic logs, and semantic store entries related to that user.