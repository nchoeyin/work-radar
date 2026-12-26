import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';

import { formatAge, formatClockTime, formatHeaderDate, formatRelativeTime } from '../../core/format';
import { Dashboard } from '../../core/models';
import { DashboardService } from '../../services/dashboard.service';
import { SyncStatusService } from '../../services/sync-status.service';
import { AiPanelComponent } from '../../shared/ai-panel/ai-panel.component';
import { SeverityBadgeComponent } from '../../shared/severity-badge/severity-badge.component';
import { SourceLinksComponent } from '../../shared/source-link/source-link.component';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink, AiPanelComponent, SeverityBadgeComponent, SourceLinksComponent],
  templateUrl: './dashboard.component.html'
})
export class DashboardComponent implements OnInit {
  private dashboardService = inject(DashboardService);
  private syncStatusService = inject(SyncStatusService);
  private router = inject(Router);

  dashboard: Dashboard | null = null;
  loading = true;
  refreshing = false;
  searchQuery = '';

  formatAge = formatAge;
  formatClockTime = formatClockTime;
  formatHeaderDate = formatHeaderDate;
  formatRelativeTime = formatRelativeTime;

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading = true;
    this.dashboardService.get().subscribe((dashboard) => {
      this.dashboard = dashboard;
      this.loading = false;
    });
  }

  refresh(): void {
    this.refreshing = true;
    this.dashboardService.refresh().subscribe((dashboard) => {
      this.dashboard = dashboard;
      this.refreshing = false;
    });
  }

  retrySource(source: string): void {
    this.syncStatusService.retry(source as any).subscribe(() => this.load());
  }

  onSearchSubmit(): void {
    const query = this.searchQuery.trim();
    if (query) {
      this.router.navigate(['/search'], { queryParams: { q: query } });
    }
  }

  get hasNoFlaggedItems(): boolean {
    return !!this.dashboard && this.dashboard.needsAttention.length === 0 && this.dashboard.blocked.length === 0;
  }

  get failedSources() {
    return this.dashboard?.syncStatuses.filter((s) => s.status === 'error') ?? [];
  }

  get allSourcesSynced(): boolean {
    return !!this.dashboard && this.dashboard.syncStatuses.every((s) => s.status === 'ok');
  }

  get greeting(): string {
    const hour = new Date().getHours();
    if (hour < 12) return 'Good morning';
    if (hour < 18) return 'Good afternoon';
    return 'Good evening';
  }
}
