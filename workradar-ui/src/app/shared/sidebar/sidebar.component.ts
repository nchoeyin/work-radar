import { CommonModule } from '@angular/common';
import { Component, OnDestroy, OnInit, inject } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';
import { Subscription, interval, startWith, switchMap } from 'rxjs';

import { SourceKind, SyncStatus } from '../../core/models';
import { SyncStatusService } from '../../services/sync-status.service';

const SOURCE_LABELS: Record<SourceKind, string> = {
  jira: 'Jira',
  github: 'GitHub',
  slack: 'Slack',
  email: 'Email'
};

@Component({
  selector: 'app-sidebar',
  standalone: true,
  imports: [CommonModule, RouterLink, RouterLinkActive],
  templateUrl: './sidebar.component.html'
})
export class SidebarComponent implements OnInit, OnDestroy {
  private syncStatusService = inject(SyncStatusService);
  private subscription?: Subscription;

  syncStatuses: SyncStatus[] = [];
  sourceLabels = SOURCE_LABELS;

  ngOnInit(): void {
    this.subscription = interval(30000)
      .pipe(
        startWith(0),
        switchMap(() => this.syncStatusService.list())
      )
      .subscribe((statuses) => (this.syncStatuses = statuses));
  }

  ngOnDestroy(): void {
    this.subscription?.unsubscribe();
  }
}
