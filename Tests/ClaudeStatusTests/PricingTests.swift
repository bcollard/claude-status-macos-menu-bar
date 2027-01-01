import XCTest
@testable import ClaudeStatus

final class PricingTests: XCTestCase {
    func testNewestModelsDoNotMatchOlderEntries() {
        let expected: [(model: String, input: Double, output: Double, cacheRead: Double)] = [
            ("claude-opus-5-6", 4, 20, 0.20),
            ("claude-opus-5", 5, 25, 0.50),
            ("claude-sonnet-5-6", 2, 10, 0.10),
            ("claude-sonnet-5", 2, 10, 0.20),
            ("claude-fable-5-2", 8, 40, 0.20),
            ("claude-mythos-5-2", 8, 40, 0.20),
            ("claude-fable-5-1", 10, 50, 0.25),
            ("claude-fable-5", 10, 50, 1.00),
        ]
        for e in expected {
            let p = Pricing.price(for: e.model)
            XCTAssertEqual(p.input, e.input, e.model)
            XCTAssertEqual(p.output, e.output, e.model)
            XCTAssertEqual(p.cacheRead, e.cacheRead, e.model)
        }
    }
}
