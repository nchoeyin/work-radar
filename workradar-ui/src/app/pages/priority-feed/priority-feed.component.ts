import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';

import { formatAge } from '../../core/format';
import { PriorityFeed, PriorityFilter } from '../../core/models';
import { PriorityFeedService } from '../../services/priority-feed.service';
import { BulkExportMenuComponent } from '../../shared/bulk-export-menu/bulk-export-menu.component';
import { ExportMenuComponent } from '../../shared/export-menu/export-menu.component';
import { SeverityBadgeComponent } from '../../shared/severity-badge/severity-badge.component';
import { SourceLinksComponent } from '../../shared/source-link/source-link.component';

@Component({
  selector: 'app-priority-feed',
  standalone: true,
  imports: [
    CommonModule,
    RouterLink,
    SeverityBadgeComponent,
    SourceLinksComponent,
    ExportMenuComponent,
    BulkExportMenuComponent
  ],
  templateUrl: './priority-feed.component.html'
})
export class PriorityFeedComponent implements OnInit {
  private priorityFeedService = inject(PriorityFeedService);
  private route = inject(ActivatedRoute);
  private router = inject(Router);

  feed: PriorityFeed | null = null;
  loading = true;
  activeFilter: PriorityFilter = 'all';

  formatAge = formatAge;

  tabs: { key: PriorityFilter; label: string }[] = [
    { key: 'all', label: 'All' },
    { key: 'needs_attention', label: 'Needs attention' },
    { key: 'blocked', label: 'Blocked' },
    { key: 'top_work', label: 'Top work' }
  ];

  ngOnInit(): void {
    const requested = this.route.snapshot.queryParamMap.get('filter') as PriorityFilter | null;
    this.activeFilter = requested ?? 'all';
    this.load();
  }

  selectFilter(filter: PriorityFilter): void {
    this.activeFilter = filter;
    this.router.navigate([], { queryParams: { filter }, queryParamsHandling: 'merge' });
    this.load();
  }

  get activeTabLabel(): string {
    return this.tabs.find((tab) => tab.key === this.activeFilter)?.label ?? 'items';
  }

  countFor(filter: PriorityFilter): number {
    if (!this.feed) return 0;
    const counts = this.feed.counts;
    return filter === 'all' ? counts.all : filter === 'needs_attention' ? counts.needsAttention : filter === 'blocked' ? counts.blocked : counts.topWork;
  }

  private load(): void {
    this.loading = true;
    this.priorityFeedService.get(this.activeFilter).subscribe((feed) => {
      this.feed = feed;
      this.loading = false;
    });
  }
}
