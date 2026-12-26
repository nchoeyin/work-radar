import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_BASE_URL } from '../core/config';
import { PriorityFeed, PriorityFilter } from '../core/models';

@Injectable({ providedIn: 'root' })
export class PriorityFeedService {
  private http = inject(HttpClient);

  get(filter: PriorityFilter): Observable<PriorityFeed> {
    return this.http.get<PriorityFeed>(`${API_BASE_URL}/priority-feed`, { params: { filter } });
  }
}
