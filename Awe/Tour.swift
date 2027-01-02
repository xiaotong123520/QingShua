import SwiftUI
import AweCore
struct SampleTour: View {
    @Environment(Router.self) var router
    @State private var path = [Int]()
    var body: some View {
        NavigationStack(path: $path) {
            WatchScreen(model: router.recommended)
                .navigationDestination(for: Int.self) { section in
                    switch section {
                    case 1: SettingsScreen().page(.grouped)
                    case 2: StreamSettings().page(.grouped)
                    default: GuideScreen().page()
                    }
                }
        }
        .preferredColorScheme(.dark)
        .task {
            try? await Task.sleep(for: .seconds(15))
            withAnimation { path = [1] }
            try? await Task.sleep(for: .seconds(3))
            withAnimation { path.append(2) }
            try? await Task.sleep(for: .seconds(3))
            withAnimation { path.removeLast() }
            try? await Task.sleep(for: .seconds(1))
            withAnimation { path.append(3) }
            try? await Task.sleep(for: .seconds(4))
            withAnimation { path = [] }
        }
    }
}
