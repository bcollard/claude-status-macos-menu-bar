import XCTest
@testable import ClaudeStatus

final class SessionLogScannerTests: XCTestCase {
    private var root: URL!

    override func setUpWithError() throws {
        root = FileManager.default.temporaryDirectory
            .appendingPathComponent("ClaudeStatusTests-\(UUID().uuidString)", isDirectory: true)
        try FileManager.default.createDirectory(at: root, withIntermediateDirectories: true)
    }

    override func tearDownWithError() throws {
        try FileManager.default.removeItem(at: root)
    }

    private func line(id: String?, request: String) -> String {
        let idField = id.map { "\"id\":\"\($0)\"," } ?? ""
        return """
        {"timestamp":"2027-01-01T10:00:00.000Z","sessionId":"s","requestId":"\(request)","message":{\(idField)"model":"claude-opus-5-6","usage":{"input_tokens":1000000,"output_tokens":10}}}
        """
    }

    private func write(_ lines: [String], to name: String) throws {
        try lines.joined(separator: "\n")
            .write(to: root.appendingPathComponent(name), atomically: true, encoding: .utf8)
    }

    private func scan() throws -> ModelUsage? {
        try SessionLogScanner.scan(since: .distantPast, in: root).byModel["claude-opus-5-6"]
    }

    func testResponseSplitOverLinesAndFilesCountsOnce() throws {
        let a = line(id: "msg_a", request: "req_a")
        try write([a, a, a, line(id: "msg_b", request: "req_b")], to: "one.jsonl")
        try write([a], to: "two.jsonl")

        let usage = try XCTUnwrap(scan())
        XCTAssertEqual(usage.messageCount, 2)
        XCTAssertEqual(usage.inputTokens, 2_000_000)
        XCTAssertEqual(usage.outputTokens, 20)
        XCTAssertEqual(try XCTUnwrap(usage.costUSD), 8.0004, accuracy: 1e-9)
    }

    func testLinesWithoutMessageIdAllCount() throws {
        let l = line(id: nil, request: "req")
        try write([l, l], to: "one.jsonl")
        XCTAssertEqual(try scan()?.messageCount, 2)
    }
}
