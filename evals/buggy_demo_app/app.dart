// Intentionally buggy fixture for evals/run_eval.py (NOT production code)
import 'dart:async';

class AnalyticsScreenState {
  bool mounted = false;
  Map<String, dynamic>? apiResponse;
  String? authToken = "EVAL_DUMMY_TOKEN_ABCDEFGHIJ";

  Future<Map<String, dynamic>> loadRevenue(dynamic db, String userId) async {
    // Seeded bug: SQL string interpolation
    final rows = await db.rawQuery("SELECT total FROM sales WHERE user_id = '$userId'");
    print("debug token: $authToken"); // Seeded bug: secret in log

    // Seeded bug: null assertion on nullable response
    final first = apiResponse!['revenue'];

    // Seeded bug: setState after await without mounted check
    await Future.delayed(const Duration(milliseconds: 10));
    setState(() {});

    // Seeded bug: hardcoded fake/mock data returned as real analytics
    return {'revenue': 99999, 'source': 'real', 'rows': rows, 'first': first};
  }

  void setState(void Function() fn) => fn();
}
