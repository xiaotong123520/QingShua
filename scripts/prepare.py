from pathlib import Path
def edit(file,a,b):
 p=Path('Awe/'+file+'.swift');s=p.read_text();assert a in s;p.write_text(s.replace(a,b,1))
edit('AweApp','RootView()', 'SampleTour()')
edit('Profile/SettingsScreen','private struct StreamSettings','struct StreamSettings')
for file,result in [('Fold','nil'),('AvoidsCamera','Gap()')]:
 p=Path('Awe/Shared/'+file+'.swift'); s=p.read_text();p.write_text(s[:s.index('        guard #available(iOS 27.1')]+ '        return '+result+'\n    }\n}\n')
edit('Feed/WatchScreen','if isMain, isFront, !guideSeen','if isFront, !guideSeen')
edit('Feed/WatchScreen','        .immersive()', '''        .task {
            try? await Task.sleep(for: .seconds(3))
            withAnimation { guideSeen = true }
            try? await Task.sleep(for: .seconds(2))
            withAnimation { wheelCenter = CGPoint(x: 196,y: 386) }
            for item in [0,1,2,3] {
                try? await Task.sleep(for: .milliseconds(550))
                withAnimation { wheelMain = item }
            }
            try? await Task.sleep(for: .milliseconds(600))
            withAnimation { wheelCenter = nil; wheelMain = nil }
            try? await Task.sleep(for: .milliseconds(650))
            withAnimation { isClean = true }
            try? await Task.sleep(for: .milliseconds(2300))
            withAnimation { isClean = false }
            try? await Task.sleep(for: .milliseconds(800))
            withAnimation { showsTools = true }
            try? await Task.sleep(for: .milliseconds(2600))
            withAnimation { showsTools = false }
        }
        .immersive()''')
core=Path('Packages/AweCore/Sources/AweCore')
p=core/'Bridge/FollowLiveLogic.swift'
p.write_text(p.read_text().replace('struct DYFollowMetadataCache {','struct DYFollowMetadataCache {\n    init(ttl: TimeInterval) { self.ttl = ttl }'))
p=core/'Danmaku/DanmakuView.swift'
p.write_text(p.read_text().replace('1 - 28 / max(bounds.width, 29)','1.0 - 28.0 / Double(max(bounds.width, 29))'))
