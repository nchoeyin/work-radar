export type Severity = 'critical' | 'high' | 'medium';
export type SourceKind = 'jira' | 'github' | 'slack' | 'email';
export type SyncState = 'ok' | 'error';
export type PriorityFilter = 'all' | 'needs_attention' | 'blocked' | 'top_work';

export interface Person {
  id: number;
  name: string;
  role: string;
  initials: string;
}

export interface SourceLink {
  source: SourceKind;
  label: string;
  url: string;
}

export interface AiContent {
  text: string | null;
  generatedAt: string | null;
  available: boolean;
  errorMessage: string | null;
}

export interface SyncStatus {
  source: SourceKind;
  status: SyncState;
  lastSyncedAt: string;
  ageMinutes: number;
  errorMessage: string | null;
}

export interface TileCounts {
  needsAttention: number;
  peopleBlocked: number;
  topWork: number;
  updatesSinceYesterday: number;
}

export interface NeedsAttentionItem {
  id: number;
  key: string;
  title: string;
  severity: Severity;
  reason: string;
  owner: Person;
  sources: SourceLink[];
  ageHours: number;
}

export interface TopWorkItem {
  id: number;
  key: string;
  rank: number;
  title: string;
  reason: string;
  owner: Person;
  severity: Severity | null;
  sources: SourceLink[];
}

export interface BlockedItem {
  id: number;
  key: string;
  title: string;
  owner: Person;
  ageHours: number;
  blockedReason: string;
  unblocker: Person | null;
  sources: SourceLink[];
}

export interface ActivityItem {
  id: number;
  occurredAt: string;
  source: SourceKind;
  description: string;
  actor: Person;
  url: string;
  workItemId: number | null;
}

export interface Dashboard {
  greetingName: string;
  today: string;
  sprintDay: string;
  lastUpdatedAt: string;
  briefing: AiContent;
  tiles: TileCounts;
  needsAttention: NeedsAttentionItem[];
  topWork: TopWorkItem[];
  blocked: BlockedItem[];
  activity: ActivityItem[];
  syncStatuses: SyncStatus[];
}

export interface PriorityFeedItem {
  id: number;
  rank: number;
  severity: Severity | null;
  isBlocked: boolean;
  key: string;
  title: string;
  reason: string;
  owner: Person;
  sources: SourceLink[];
  ageHours: number;
}

export interface PriorityFeedCounts {
  all: number;
  needsAttention: number;
  blocked: number;
  topWork: number;
}

export interface PriorityFeed {
  filter: PriorityFilter;
  counts: PriorityFeedCounts;
  items: PriorityFeedItem[];
}

export interface JiraDetail {
  issueType: string;
  status: string;
  priority: string;
  assignee: string;
  reporter: string;
  labels: string[];
}

export interface GithubDetail {
  prNumber: number;
  branch: string;
  baseBranch: string;
  state: string;
  reviewers: string[];
  filesChanged: number;
  additions: number;
  deletions: number;
  ciStatus: string;
}

export interface SlackReaction {
  emoji: string;
  count: number;
}

export interface SlackDetail {
  channel: string;
  threadReplyCount: number;
  reactions: SlackReaction[];
}

export interface EmailDetail {
  subject: string;
  fromAddress: string;
  toAddresses: string[];
  ccAddresses: string[];
}

export type EvidenceDetail = JiraDetail | GithubDetail | SlackDetail | EmailDetail;

export interface Evidence {
  id: number;
  source: SourceKind;
  title: string;
  excerpt: string;
  author: Person | null;
  occurredAt: string;
  url: string;
  workItemId: number | null;
  details: EvidenceDetail | null;
}

export interface ItemAi extends AiContent {
  nextStep: string | null;
}

export interface ItemSidePanel {
  flagRule: string | null;
  owner: Person;
  reviewer: Person | null;
  affected: Person[];
  unblocker: Person | null;
  blockedReason: string | null;
  blockedSince: string | null;
  timeline: Evidence[];
}

export interface ItemDetail {
  id: number;
  key: string;
  title: string;
  component: string;
  severity: Severity | null;
  isBlocked: boolean;
  ageHours: number;
  createdAt: string;
  ai: ItemAi;
  evidence: Evidence[];
  sidePanel: ItemSidePanel;
}

export interface SearchResult {
  id: number;
  source: SourceKind;
  title: string;
  author: Person | null;
  occurredAt: string;
  url: string;
  snippet: string;
  workItemId: number | null;
}

export interface SearchCounts {
  all: number;
  jira: number;
  github: number;
  slack: number;
  email: number;
}

export interface SearchResponse {
  query: string;
  answer: string | null;
  answerAvailable: boolean;
  answerErrorMessage: string | null;
  counts: SearchCounts;
  results: SearchResult[];
}
