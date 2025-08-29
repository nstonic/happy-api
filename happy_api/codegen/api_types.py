from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class MatterMostApiType(BaseModel):
    model_config = ConfigDict(
        validate_default=True,
        validate_assignment=True,
        use_attribute_docstrings=True,
    )


class UsersStats(MatterMostApiType):
    total_users_count: int | None = None


class Team(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a team was created"""
    update_at: int | None = None
    """The time in milliseconds a team was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a team was deleted"""
    display_name: str | None = None
    name: str | None = None
    description: str | None = None
    email: str | None = None
    type: str | None = None
    allowed_domains: str | None = None
    invite_id: str | None = None
    allow_open_invite: bool | None = None
    policy_id: str | None = None
    """
    The data retention policy to which this team has been assigned. If no such policy exists,
    or the caller does not have the `sysconsole_read_compliance_data_retention` permission,
    this field will be null.
    """


class TeamStats(MatterMostApiType):
    team_id: str | None = None
    total_member_count: int | None = None


class TeamExists(MatterMostApiType):
    exists: bool | None = None


class Channel(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a channel was created"""
    update_at: int | None = None
    """The time in milliseconds a channel was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a channel was deleted"""
    team_id: str | None = None
    type: str | None = None
    display_name: str | None = None
    name: str | None = None
    header: str | None = None
    purpose: str | None = None
    last_post_at: int | None = None
    """The time in milliseconds of the last post of a channel"""
    total_msg_count: int | None = None
    extra_update_at: int | None = Field(None, deprecated=True)
    """Deprecated in Mattermost 5.0 release"""
    creator_id: str | None = None


class ChannelStats(MatterMostApiType):
    channel_id: str | None = None
    member_count: int | None = None


class ChannelWithTeamData(Channel):
    team_display_name: str | None = None
    """The display name of the team to which this channel belongs."""
    team_name: str | None = None
    """The name of the team to which this channel belongs."""
    team_update_at: int | None = None
    """The time at which the team to which this channel belongs was last updated."""
    policy_id: str | None = None
    """The data retention policy to which this team has been assigned.
    If no such policy exists, or the caller does not have the `sysconsole_read_compliance_data_retention` permission,
    this field will be null."""


class ChannelListWithTeamData(MatterMostApiType):
    __root__: list[ChannelWithTeamData]


class ChannelBookmark(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a channel bookmark was created"""
    update_at: int | None = None
    """The time in milliseconds a channel bookmark was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a channel bookmark was deleted"""
    channel_id: str | None = None
    owner_id: str | None = None
    """The ID of the user that the channel bookmark belongs to"""
    file_id: str | None = None
    """The ID of the file associated with the channel bookmark"""
    display_name: str | None = None
    sort_order: int | None = None
    """The order of the channel bookmark"""
    link_url: str | None = None
    """The URL associated with the channel bookmark"""
    image_url: str | None = None
    """The URL of the image associated with the channel bookmark"""
    emoji: str | None = None
    type: Literal['list', 'file'] | None = None
    original_id: str | None = None
    """The ID of the original channel bookmark"""
    parent_id: str | None = None
    """The ID of the parent channel bookmark"""


class PropertyField(MatterMostApiType):
    id: str | None = None
    group_id: str | None = None
    name: str | None = None
    type: str | None = None
    attrs: dict[str, Any] | None = None
    target_id: str | None = None
    target_type: str | None = None
    create_at: int | None = None
    update_at: int | None = None
    delete_at: int | None = None


class PropertyFieldPatch(MatterMostApiType):
    name: str | None = None
    type: str | None = None
    attrs: dict[str, Any] | None = None
    target_id: str | None = None
    target_type: str | None = None


class PropertyValue(MatterMostApiType):
    id: str | None = None
    target_id: str | None = None
    target_type: str | None = None
    group_id: str | None = None
    field_id: str | None = None
    value: str | None = None
    create_at: int | None = None
    update_at: int | None = None
    delete_at: int | None = None


class Embed(MatterMostApiType):
    type: Literal['image', 'message_attachment', 'opengraph', 'link'] | None = None
    """The type of content that is embedded in this point."""
    url: str | None = None
    """The URL of the embedded content, if one exists."""
    data: dict[str, Any] | None = None
    """Any additional information about the embedded content. Only used at this time to store OpenGraph metadata.
    This field will be null for non-OpenGraph embeds."""


class Image(MatterMostApiType):
    height: int | None = None
    width: int | None = None


class Images(MatterMostApiType):
    pass


class Priority(MatterMostApiType):
    priority: str | None = None
    """The priority label of a post, could be either empty, important, or urgent."""
    requested_ack: bool | None = None
    """Whether the post author has requested for acknowledgements or not."""


class TeamMap(MatterMostApiType):
    team_id: Team | None = None


class TeamMember(MatterMostApiType):
    team_id: str | None = None
    """The ID of the team this member belongs to."""
    user_id: str | None = None
    """The ID of the user this member relates to."""
    roles: str | None = None
    """The complete list of roles assigned to this team member, as a space-separated list of role names,
    including any roles granted implicitly through permissions schemes."""
    delete_at: int | None = None
    """The time in milliseconds that this team member was deleted."""
    scheme_user: bool | None = None
    """Whether this team member holds the default user role defined by the team's permissions scheme."""
    scheme_admin: bool | None = None
    """Whether this team member holds the default admin role defined by the team's permissions scheme."""
    explicit_roles: str | None = None
    """The list of roles explicitly assigned to this team member, as a space separated list of role names.
    This list does *not* include any roles granted implicitly through permissions schemes."""


class TeamUnread(MatterMostApiType):
    team_id: str | None = None
    msg_count: int | None = None
    mention_count: int | None = None


class ChannelUnread(MatterMostApiType):
    team_id: str | None = None
    channel_id: str | None = None
    msg_count: int | None = None
    mention_count: int | None = None


class ChannelUnreadAt(MatterMostApiType):
    team_id: str | None = None
    """The ID of the team the channel belongs to."""
    channel_id: str | None = None
    """The ID of the channel the user has access to.."""
    msg_count: int | None = None
    """No. of messages the user has already read."""
    mention_count: int | None = None
    """No. of mentions the user has within the unread posts of the channel."""
    last_viewed_at: int | None = None
    """time in milliseconds when the user last viewed the channel."""


class Session(MatterMostApiType):
    create_at: int | None = None
    """The time in milliseconds a session was created"""
    device_id: str | None = None
    expires_at: int | None = None
    """The time in milliseconds a session will expire"""
    id: str | None = None
    is_oauth: bool | None = None
    last_activity_at: int | None = None
    """The time in milliseconds of the last activity of a session"""
    props: dict[str, Any] | None = None
    roles: str | None = None
    team_members: list[TeamMember] | None = None
    token: str | None = None
    user_id: str | None = None


class FileInfo(MatterMostApiType):
    id: str | None = None
    """The unique identifier for this file"""
    user_id: str | None = None
    """The ID of the user that uploaded this file"""
    post_id: str | None = None
    """If this file is attached to a post, the ID of that post"""
    create_at: int | None = None
    """The time in milliseconds a file was created"""
    update_at: int | None = None
    """The time in milliseconds a file was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a file was deleted"""
    name: str | None = None
    """The name of the file"""
    extension: str | None = None
    """The extension at the end of the file name"""
    size: int | None = None
    """The size of the file in bytes"""
    mime_type: str | None = None
    """The MIME type of the file"""
    width: int | None = None
    """If this file is an image, the width of the file"""
    height: int | None = None
    """If this file is an image, the height of the file"""
    has_preview_image: bool | None = None
    """If this file is an image, whether or not it has a preview-sized version"""


class Preference(MatterMostApiType):
    user_id: str | None = None
    """The ID of the user that owns this preference"""
    category: str | None = None
    name: str | None = None
    value: str | None = None


class UserAuthData(MatterMostApiType):
    auth_data: str
    """Service-specific authentication data"""
    auth_service: str
    """The authentication service such as "email", "gitlab", or "ldap\""""


class IncomingWebhook(MatterMostApiType):
    id: str | None = None
    """The unique identifier for this incoming webhook"""
    create_at: int | None = None
    """The time in milliseconds a incoming webhook was created"""
    update_at: int | None = None
    """The time in milliseconds a incoming webhook was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a incoming webhook was deleted"""
    channel_id: str | None = None
    """The ID of a public channel or private group that receives the webhook payloads"""
    description: str | None = None
    """The description for this incoming webhook"""
    display_name: str | None = None
    """The display name for this incoming webhook"""


class OutgoingWebhook(MatterMostApiType):
    id: str | None = None
    """The unique identifier for this outgoing webhook"""
    create_at: int | None = None
    """The time in milliseconds a outgoing webhook was created"""
    update_at: int | None = None
    """The time in milliseconds a outgoing webhook was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a outgoing webhook was deleted"""
    creator_id: str | None = None
    """The Id of the user who created the webhook"""
    team_id: str | None = None
    """The ID of the team that the webhook watchs"""
    channel_id: str | None = None
    """The ID of a public channel that the webhook watchs"""
    description: str | None = None
    """The description for this outgoing webhook"""
    display_name: str | None = None
    """The display name for this outgoing webhook"""
    trigger_words: list[str] | None = None
    """List of words for the webhook to trigger on"""
    trigger_when: int | None = None
    """When to trigger the webhook, `0` when a trigger word is present at all
    and `1` if the message starts with a trigger word"""
    callback_urls: list[str] | None = None
    """The URLs to POST the payloads to when the webhook is triggered"""
    content_type: str | None = 'application/x-www-form-urlencoded'
    """The format to POST the data in, either `application/json` or `application/x-www-form-urlencoded`"""


class Reaction(MatterMostApiType):
    user_id: str | None = None
    """The ID of the user that made this reaction"""
    post_id: str | None = None
    """The ID of the post to which this reaction was made"""
    emoji_name: str | None = None
    """The name of the emoji that was used for this reaction"""
    create_at: int | None = None
    """The time in milliseconds this reaction was made"""


class NewTeamMember(MatterMostApiType):
    id: str | None = None
    """The user's ID."""
    username: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    nickname: str | None = None
    position: str | None = None
    """The user's position field value."""
    create_at: int | None = None
    """The creation timestamp of the team member record."""


class NewTeamMembersList(MatterMostApiType):
    has_next: bool | None = None
    """Indicates if there is another page of new team members that can be fetched."""
    items: list[NewTeamMember] | None = None
    """List of new team members."""
    total_count: int | None = None
    """The total count of new team members for the given time range."""


class Emoji(MatterMostApiType):
    id: str | None = None
    """The ID of the emoji"""
    creator_id: str | None = None
    """The ID of the user that made the emoji"""
    name: str | None = None
    """The name of the emoji"""
    create_at: int | None = None
    """The time in milliseconds the emoji was made"""
    update_at: int | None = None
    """The time in milliseconds the emoji was last updated"""
    delete_at: int | None = None
    """The time in milliseconds the emoji was deleted"""


class Command(MatterMostApiType):
    id: str | None = None
    """The ID of the slash command"""
    token: str | None = None
    """The token which is used to verify the source of the payload"""
    create_at: int | None = None
    """The time in milliseconds the command was created"""
    update_at: int | None = None
    """The time in milliseconds the command was last updated"""
    delete_at: int | None = None
    """The time in milliseconds the command was deleted, 0 if never deleted"""
    creator_id: str | None = None
    """The user id for the commands creator"""
    team_id: str | None = None
    """The team id for which this command is configured"""
    trigger: str | None = None
    """The string that triggers this command"""
    method: str | None = None
    """Is the trigger done with HTTP Get ('G') or HTTP Post ('P')"""
    username: str | None = None
    """What is the username for the response post"""
    icon_url: str | None = None
    """The url to find the icon for this users avatar"""
    auto_complete: bool | None = None
    """Use auto complete for this command"""
    auto_complete_desc: str | None = None
    """The description for this command shown when selecting the command"""
    auto_complete_hint: str | None = None
    """The hint for this command"""
    display_name: str | None = None
    """Display name for the command"""
    description: str | None = None
    """Description for this command"""
    url: str | None = None
    """The URL that is triggered"""


class AutocompleteSuggestion(MatterMostApiType):
    Complete: str | None = None
    """Completed suggestion"""
    Suggestion: str | None = None
    """Predicted text user might want to input"""
    Hint: str | None = None
    """Hint about suggested input"""
    Description: str | None = None
    """Description of the suggested command"""
    IconData: str | None = None
    """Base64 encoded svg image"""


class SlackAttachmentField(MatterMostApiType):
    Title: str | None = None
    Value: str | None = None
    """The value of the attachment, set as string but capable with golang interface"""
    Short: bool | None = None


class StatusOK(MatterMostApiType):
    status: str | None = None
    """Will contain "ok" if the request was successful and there was nothing else to return"""


class Image1(MatterMostApiType):
    url: str | None = None
    secure_url: str | None = None
    type: str | None = None
    width: int | None = None
    height: int | None = None


class Video(MatterMostApiType):
    url: str | None = None
    secure_url: str | None = None
    type: str | None = None
    width: int | None = None
    height: int | None = None


class Audio(MatterMostApiType):
    url: str | None = None
    secure_url: str | None = None
    type: str | None = None


class Author(MatterMostApiType):
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    gender: str | None = None


class Article(MatterMostApiType):
    published_time: str | None = None
    modified_time: str | None = None
    expiration_time: str | None = None
    section: str | None = None
    tags: list[str] | None = None
    authors: list[Author] | None = None


class Book(MatterMostApiType):
    isbn: str | None = None
    release_date: str | None = None
    tags: list[str] | None = None
    authors: list[Author] | None = None


class Profile(MatterMostApiType):
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    gender: str | None = None


class OpenGraph(MatterMostApiType):
    type: str | None = None
    url: str | None = None
    title: str | None = None
    description: str | None = None
    determiner: str | None = None
    site_name: str | None = None
    locale: str | None = None
    locales_alternate: list[str] | None = None
    images: list[Image1] | None = None
    videos: list[Video] | None = None
    audios: list[Audio] | None = None
    article: Article | None = None
    """Article object used in OpenGraph metadata of a webpage, if type is article"""
    book: Book | None = None
    """Book object used in OpenGraph metadata of a webpage, if type is book"""
    profile: Profile | None = None


class Audit(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a audit was created"""
    user_id: str | None = None
    action: str | None = None
    extra_info: str | None = None
    ip_address: str | None = None
    session_id: str | None = None


class ServiceSettings(MatterMostApiType):
    SiteURL: str | None = None
    ListenAddress: str | None = None
    ConnectionSecurity: str | None = None
    TLSCertFile: str | None = None
    TLSKeyFile: str | None = None
    UseLetsEncrypt: bool | None = None
    LetsEncryptCertificateCacheFile: str | None = None
    Forward80To443: bool | None = None
    ReadTimeout: int | None = None
    WriteTimeout: int | None = None
    MaximumLoginAttempts: int | None = None
    SegmentDeveloperKey: str | None = None
    GoogleDeveloperKey: str | None = None
    EnableOAuthServiceProvider: bool | None = None
    EnableIncomingWebhooks: bool | None = None
    EnableOutgoingWebhooks: bool | None = None
    EnableCommands: bool | None = None
    EnableOnlyAdminIntegrations: bool | None = None
    EnablePostUsernameOverride: bool | None = None
    EnablePostIconOverride: bool | None = None
    EnableTesting: bool | None = None
    EnableDeveloper: bool | None = None
    EnableSecurityFixAlert: bool | None = None
    EnableInsecureOutgoingConnections: bool | None = None
    EnableMultifactorAuthentication: bool | None = None
    EnforceMultifactorAuthentication: bool | None = None
    AllowCorsFrom: str | None = None
    SessionLengthWebInDays: int | None = None
    SessionLengthMobileInDays: int | None = None
    SessionLengthSSOInDays: int | None = None
    SessionCacheInMinutes: int | None = None
    WebsocketSecurePort: int | None = None
    WebsocketPort: int | None = None
    WebserverMode: str | None = None
    EnableCustomEmoji: bool | None = None
    RestrictCustomEmojiCreation: str | None = None


class TeamSettings(MatterMostApiType):
    SiteName: str | None = None
    MaxUsersPerTeam: int | None = None
    EnableTeamCreation: bool | None = None
    EnableUserCreation: bool | None = None
    EnableOpenServer: bool | None = None
    RestrictCreationToDomains: str | None = None
    EnableCustomBrand: bool | None = None
    CustomBrandText: str | None = None
    CustomDescriptionText: str | None = None
    RestrictDirectMessage: str | None = None
    RestrictTeamInvite: str | None = None
    RestrictPublicChannelManagement: str | None = None
    RestrictPrivateChannelManagement: str | None = None
    RestrictPublicChannelCreation: str | None = None
    RestrictPrivateChannelCreation: str | None = None
    RestrictPublicChannelDeletion: str | None = None
    RestrictPrivateChannelDeletion: str | None = None
    UserStatusAwayTimeout: int | None = None
    MaxChannelsPerTeam: int | None = None
    MaxNotificationsPerChannel: int | None = None


class SqlSettings(MatterMostApiType):
    DriverName: str | None = None
    DataSource: str | None = None
    DataSourceReplicas: list[str] | None = None
    MaxIdleConns: int | None = None
    MaxOpenConns: int | None = None
    Trace: bool | None = None
    AtRestEncryptKey: str | None = None


class LogSettings(MatterMostApiType):
    EnableConsole: bool | None = None
    ConsoleLevel: str | None = None
    EnableFile: bool | None = None
    FileLevel: str | None = None
    FileLocation: str | None = None
    EnableWebhookDebugging: bool | None = None
    EnableDiagnostics: bool | None = None


class PasswordSettings(MatterMostApiType):
    MinimumLength: int | None = None
    Lowercase: bool | None = None
    Number: bool | None = None
    Uppercase: bool | None = None
    Symbol: bool | None = None


class FileSettings(MatterMostApiType):
    MaxFileSize: int | None = None
    DriverName: str | None = None
    Directory: str | None = None
    EnablePublicLink: bool | None = None
    PublicLinkSalt: str | None = None
    ThumbnailWidth: int | None = None
    ThumbnailHeight: int | None = None
    PreviewWidth: int | None = None
    PreviewHeight: int | None = None
    ProfileWidth: int | None = None
    ProfileHeight: int | None = None
    InitialFont: str | None = None
    AmazonS3AccessKeyId: str | None = None
    AmazonS3SecretAccessKey: str | None = None
    AmazonS3Bucket: str | None = None
    AmazonS3Region: str | None = None
    AmazonS3Endpoint: str | None = None
    AmazonS3SSL: bool | None = None
    AmazonS3StorageClass: str | None = None


class EmailSettings(MatterMostApiType):
    EnableSignUpWithEmail: bool | None = None
    EnableSignInWithEmail: bool | None = None
    EnableSignInWithUsername: bool | None = None
    SendEmailNotifications: bool | None = None
    RequireEmailVerification: bool | None = None
    FeedbackName: str | None = None
    FeedbackEmail: str | None = None
    FeedbackOrganization: str | None = None
    SMTPUsername: str | None = None
    SMTPPassword: str | None = None
    SMTPServer: str | None = None
    SMTPPort: str | None = None
    ConnectionSecurity: str | None = None
    InviteSalt: str | None = None
    PasswordResetSalt: str | None = None
    SendPushNotifications: bool | None = None
    PushNotificationServer: str | None = None
    PushNotificationContents: str | None = None
    EnableEmailBatching: bool | None = None
    EmailBatchingBufferSize: int | None = None
    EmailBatchingInterval: int | None = None


class RateLimitSettings(MatterMostApiType):
    Enable: bool | None = None
    PerSec: int | None = None
    MaxBurst: int | None = None
    MemoryStoreSize: int | None = None
    VaryByRemoteAddr: bool | None = None
    VaryByHeader: str | None = None


class PrivacySettings(MatterMostApiType):
    ShowEmailAddress: bool | None = None
    ShowFullName: bool | None = None


class SupportSettings(MatterMostApiType):
    TermsOfServiceLink: str | None = None
    PrivacyPolicyLink: str | None = None
    AboutLink: str | None = None
    HelpLink: str | None = None
    ReportAProblemLink: str | None = None
    ReportAProblemType: str | None = None
    ReportAProblemMail: str | None = None
    AllowDownloadLogs: bool | None = None
    SupportEmail: str | None = None


class GitLabSettings(MatterMostApiType):
    Enable: bool | None = None
    Secret: str | None = None
    Id: str | None = None
    Scope: str | None = None
    AuthEndpoint: str | None = None
    TokenEndpoint: str | None = None
    UserApiEndpoint: str | None = None


class GoogleSettings(MatterMostApiType):
    Enable: bool | None = None
    Secret: str | None = None
    Id: str | None = None
    Scope: str | None = None
    AuthEndpoint: str | None = None
    TokenEndpoint: str | None = None
    UserApiEndpoint: str | None = None


class Office365Settings(MatterMostApiType):
    Enable: bool | None = None
    Secret: str | None = None
    Id: str | None = None
    Scope: str | None = None
    AuthEndpoint: str | None = None
    TokenEndpoint: str | None = None
    UserApiEndpoint: str | None = None


class LdapSettings(MatterMostApiType):
    Enable: bool | None = None
    LdapServer: str | None = None
    LdapPort: int | None = None
    ConnectionSecurity: str | None = None
    BaseDN: str | None = None
    BindUsername: str | None = None
    BindPassword: str | None = None
    UserFilter: str | None = None
    FirstNameAttribute: str | None = None
    LastNameAttribute: str | None = None
    EmailAttribute: str | None = None
    UsernameAttribute: str | None = None
    NicknameAttribute: str | None = None
    IdAttribute: str | None = None
    PositionAttribute: str | None = None
    SyncIntervalMinutes: int | None = None
    SkipCertificateVerification: bool | None = None
    QueryTimeout: int | None = None
    MaxPageSize: int | None = None
    LoginFieldName: str | None = None


class ComplianceSettings(MatterMostApiType):
    Enable: bool | None = None
    Directory: str | None = None
    EnableDaily: bool | None = None


class LocalizationSettings(MatterMostApiType):
    DefaultServerLocale: str | None = None
    DefaultClientLocale: str | None = None
    AvailableLocales: str | None = None


class SamlSettings(MatterMostApiType):
    Enable: bool | None = None
    Verify: bool | None = None
    Encrypt: bool | None = None
    IdpUrl: str | None = None
    IdpDescriptorUrl: str | None = None
    AssertionConsumerServiceURL: str | None = None
    IdpCertificateFile: str | None = None
    PublicCertificateFile: str | None = None
    PrivateKeyFile: str | None = None
    FirstNameAttribute: str | None = None
    LastNameAttribute: str | None = None
    EmailAttribute: str | None = None
    UsernameAttribute: str | None = None
    NicknameAttribute: str | None = None
    LocaleAttribute: str | None = None
    PositionAttribute: str | None = None
    LoginButtonText: str | None = None


class NativeAppSettings(MatterMostApiType):
    AppDownloadLink: str | None = None
    AndroidAppDownloadLink: str | None = None
    IosAppDownloadLink: str | None = None


class ClusterSettings(MatterMostApiType):
    Enable: bool | None = None
    InterNodeListenAddress: str | None = None
    InterNodeUrls: list[str] | None = None


class MetricsSettings(MatterMostApiType):
    Enable: bool | None = None
    BlockProfileRate: int | None = None
    ListenAddress: str | None = None


class AnalyticsSettings(MatterMostApiType):
    MaxUsersForStatistics: int | None = None


class Config(MatterMostApiType):
    ServiceSettings: ServiceSettings | None = None
    TeamSettings: TeamSettings | None = None
    SqlSettings: SqlSettings | None = None
    LogSettings: LogSettings | None = None
    PasswordSettings: PasswordSettings | None = None
    FileSettings: FileSettings | None = None
    EmailSettings: EmailSettings | None = None
    RateLimitSettings: RateLimitSettings | None = None
    PrivacySettings: PrivacySettings | None = None
    SupportSettings: SupportSettings | None = None
    GitLabSettings: GitLabSettings | None = None
    GoogleSettings: GoogleSettings | None = None
    Office365Settings: Office365Settings | None = None
    LdapSettings: LdapSettings | None = None
    ComplianceSettings: ComplianceSettings | None = None
    LocalizationSettings: LocalizationSettings | None = None
    SamlSettings: SamlSettings | None = None
    NativeAppSettings: NativeAppSettings | None = None
    ClusterSettings: ClusterSettings | None = None
    MetricsSettings: MetricsSettings | None = None
    AnalyticsSettings: AnalyticsSettings | None = None


class ServiceSettings1(MatterMostApiType):
    SiteURL: bool | None = None
    ListenAddress: bool | None = None
    ConnectionSecurity: bool | None = None
    TLSCertFile: bool | None = None
    TLSKeyFile: bool | None = None
    UseLetsEncrypt: bool | None = None
    LetsEncryptCertificateCacheFile: bool | None = None
    Forward80To443: bool | None = None
    ReadTimeout: bool | None = None
    WriteTimeout: bool | None = None
    MaximumLoginAttempts: bool | None = None
    SegmentDeveloperKey: bool | None = None
    GoogleDeveloperKey: bool | None = None
    EnableOAuthServiceProvider: bool | None = None
    EnableIncomingWebhooks: bool | None = None
    EnableOutgoingWebhooks: bool | None = None
    EnableCommands: bool | None = None
    EnableOnlyAdminIntegrations: bool | None = None
    EnablePostUsernameOverride: bool | None = None
    EnablePostIconOverride: bool | None = None
    EnableTesting: bool | None = None
    EnableDeveloper: bool | None = None
    EnableSecurityFixAlert: bool | None = None
    EnableInsecureOutgoingConnections: bool | None = None
    EnableMultifactorAuthentication: bool | None = None
    EnforceMultifactorAuthentication: bool | None = None
    AllowCorsFrom: bool | None = None
    SessionLengthWebInDays: bool | None = None
    SessionLengthMobileInDays: bool | None = None
    SessionLengthSSOInDays: bool | None = None
    SessionCacheInMinutes: bool | None = None
    WebsocketSecurePort: bool | None = None
    WebsocketPort: bool | None = None
    WebserverMode: bool | None = None
    EnableCustomEmoji: bool | None = None
    RestrictCustomEmojiCreation: bool | None = None


class TeamSettings1(MatterMostApiType):
    SiteName: bool | None = None
    MaxUsersPerTeam: bool | None = None
    EnableTeamCreation: bool | None = None
    EnableUserCreation: bool | None = None
    EnableOpenServer: bool | None = None
    RestrictCreationToDomains: bool | None = None
    EnableCustomBrand: bool | None = None
    CustomBrandText: bool | None = None
    CustomDescriptionText: bool | None = None
    RestrictDirectMessage: bool | None = None
    RestrictTeamInvite: bool | None = None
    RestrictPublicChannelManagement: bool | None = None
    RestrictPrivateChannelManagement: bool | None = None
    RestrictPublicChannelCreation: bool | None = None
    RestrictPrivateChannelCreation: bool | None = None
    RestrictPublicChannelDeletion: bool | None = None
    RestrictPrivateChannelDeletion: bool | None = None
    UserStatusAwayTimeout: bool | None = None
    MaxChannelsPerTeam: bool | None = None
    MaxNotificationsPerChannel: bool | None = None


class SqlSettings1(MatterMostApiType):
    DriverName: bool | None = None
    DataSource: bool | None = None
    DataSourceReplicas: bool | None = None
    MaxIdleConns: bool | None = None
    MaxOpenConns: bool | None = None
    Trace: bool | None = None
    AtRestEncryptKey: bool | None = None


class LogSettings1(MatterMostApiType):
    EnableConsole: bool | None = None
    ConsoleLevel: bool | None = None
    EnableFile: bool | None = None
    FileLevel: bool | None = None
    FileLocation: bool | None = None
    EnableWebhookDebugging: bool | None = None
    EnableDiagnostics: bool | None = None


class PasswordSettings1(MatterMostApiType):
    MinimumLength: bool | None = None
    Lowercase: bool | None = None
    Number: bool | None = None
    Uppercase: bool | None = None
    Symbol: bool | None = None


class FileSettings1(MatterMostApiType):
    MaxFileSize: bool | None = None
    DriverName: bool | None = None
    Directory: bool | None = None
    EnablePublicLink: bool | None = None
    PublicLinkSalt: bool | None = None
    ThumbnailWidth: bool | None = None
    ThumbnailHeight: bool | None = None
    PreviewWidth: bool | None = None
    PreviewHeight: bool | None = None
    ProfileWidth: bool | None = None
    ProfileHeight: bool | None = None
    InitialFont: bool | None = None
    AmazonS3AccessKeyId: bool | None = None
    AmazonS3SecretAccessKey: bool | None = None
    AmazonS3Bucket: bool | None = None
    AmazonS3Region: bool | None = None
    AmazonS3Endpoint: bool | None = None
    AmazonS3SSL: bool | None = None
    AmazonS3StorageClass: str | None = None


class EmailSettings1(MatterMostApiType):
    EnableSignUpWithEmail: bool | None = None
    EnableSignInWithEmail: bool | None = None
    EnableSignInWithUsername: bool | None = None
    SendEmailNotifications: bool | None = None
    RequireEmailVerification: bool | None = None
    FeedbackName: bool | None = None
    FeedbackEmail: bool | None = None
    FeedbackOrganization: bool | None = None
    SMTPUsername: bool | None = None
    SMTPPassword: bool | None = None
    SMTPServer: bool | None = None
    SMTPPort: bool | None = None
    ConnectionSecurity: bool | None = None
    InviteSalt: bool | None = None
    PasswordResetSalt: bool | None = None
    SendPushNotifications: bool | None = None
    PushNotificationServer: bool | None = None
    PushNotificationContents: bool | None = None
    EnableEmailBatching: bool | None = None
    EmailBatchingBufferSize: bool | None = None
    EmailBatchingInterval: bool | None = None


class RateLimitSettings1(MatterMostApiType):
    Enable: bool | None = None
    PerSec: bool | None = None
    MaxBurst: bool | None = None
    MemoryStoreSize: bool | None = None
    VaryByRemoteAddr: bool | None = None
    VaryByHeader: bool | None = None


class SupportSettings1(MatterMostApiType):
    TermsOfServiceLink: bool | None = None
    PrivacyPolicyLink: bool | None = None
    AboutLink: bool | None = None
    HelpLink: bool | None = None
    ReportAProblemLink: bool | None = None
    ReportAProblemType: bool | None = None
    ReportAProblemMail: bool | None = None
    AllowDownloadLogs: bool | None = None
    SupportEmail: bool | None = None


class GitLabSettings1(MatterMostApiType):
    Enable: bool | None = None
    Secret: bool | None = None
    Id: bool | None = None
    Scope: bool | None = None
    AuthEndpoint: bool | None = None
    TokenEndpoint: bool | None = None
    UserApiEndpoint: bool | None = None


class GoogleSettings1(MatterMostApiType):
    Enable: bool | None = None
    Secret: bool | None = None
    Id: bool | None = None
    Scope: bool | None = None
    AuthEndpoint: bool | None = None
    TokenEndpoint: bool | None = None
    UserApiEndpoint: bool | None = None


class Office365Settings1(MatterMostApiType):
    Enable: bool | None = None
    Secret: bool | None = None
    Id: bool | None = None
    Scope: bool | None = None
    AuthEndpoint: bool | None = None
    TokenEndpoint: bool | None = None
    UserApiEndpoint: bool | None = None


class LdapSettings1(MatterMostApiType):
    Enable: bool | None = None
    LdapServer: bool | None = None
    LdapPort: bool | None = None
    ConnectionSecurity: bool | None = None
    BaseDN: bool | None = None
    BindUsername: bool | None = None
    BindPassword: bool | None = None
    UserFilter: bool | None = None
    FirstNameAttribute: bool | None = None
    LastNameAttribute: bool | None = None
    EmailAttribute: bool | None = None
    UsernameAttribute: bool | None = None
    NicknameAttribute: bool | None = None
    IdAttribute: bool | None = None
    PositionAttribute: bool | None = None
    SyncIntervalMinutes: bool | None = None
    SkipCertificateVerification: bool | None = None
    QueryTimeout: bool | None = None
    MaxPageSize: bool | None = None
    LoginFieldName: bool | None = None


class ComplianceSettings1(MatterMostApiType):
    Enable: bool | None = None
    Directory: bool | None = None
    EnableDaily: bool | None = None


class LocalizationSettings1(MatterMostApiType):
    DefaultServerLocale: bool | None = None
    DefaultClientLocale: bool | None = None
    AvailableLocales: bool | None = None


class SamlSettings1(MatterMostApiType):
    Enable: bool | None = None
    Verify: bool | None = None
    Encrypt: bool | None = None
    IdpUrl: bool | None = None
    IdpDescriptorUrl: bool | None = None
    AssertionConsumerServiceURL: bool | None = None
    IdpCertificateFile: bool | None = None
    PublicCertificateFile: bool | None = None
    PrivateKeyFile: bool | None = None
    FirstNameAttribute: bool | None = None
    LastNameAttribute: bool | None = None
    EmailAttribute: bool | None = None
    UsernameAttribute: bool | None = None
    NicknameAttribute: bool | None = None
    LocaleAttribute: bool | None = None
    PositionAttribute: bool | None = None
    LoginButtonText: bool | None = None


class NativeAppSettings1(MatterMostApiType):
    AppDownloadLink: bool | None = None
    AndroidAppDownloadLink: bool | None = None
    IosAppDownloadLink: bool | None = None


class ClusterSettings1(MatterMostApiType):
    Enable: bool | None = None
    InterNodeListenAddress: bool | None = None
    InterNodeUrls: bool | None = None


class MetricsSettings1(MatterMostApiType):
    Enable: bool | None = None
    BlockProfileRate: bool | None = None
    ListenAddress: bool | None = None


class AnalyticsSettings1(MatterMostApiType):
    MaxUsersForStatistics: bool | None = None


class EnvironmentConfig(MatterMostApiType):
    ServiceSettings: ServiceSettings1 | None = None
    TeamSettings: TeamSettings1 | None = None
    SqlSettings: SqlSettings1 | None = None
    LogSettings: LogSettings1 | None = None
    PasswordSettings: PasswordSettings1 | None = None
    FileSettings: FileSettings1 | None = None
    EmailSettings: EmailSettings1 | None = None
    RateLimitSettings: RateLimitSettings1 | None = None
    PrivacySettings: PrivacySettings | None = None
    SupportSettings: SupportSettings1 | None = None
    GitLabSettings: GitLabSettings1 | None = None
    GoogleSettings: GoogleSettings1 | None = None
    Office365Settings: Office365Settings1 | None = None
    LdapSettings: LdapSettings1 | None = None
    ComplianceSettings: ComplianceSettings1 | None = None
    LocalizationSettings: LocalizationSettings1 | None = None
    SamlSettings: SamlSettings1 | None = None
    NativeAppSettings: NativeAppSettings1 | None = None
    ClusterSettings: ClusterSettings1 | None = None
    MetricsSettings: MetricsSettings1 | None = None
    AnalyticsSettings: AnalyticsSettings1 | None = None


class SamlCertificateStatus(MatterMostApiType):
    idp_certificate_file: bool | None = None
    """Status is good when `true`"""
    public_certificate_file: bool | None = None
    """Status is good when `true`"""
    private_key_file: bool | None = None
    """Status is good when `true`"""


class Compliance(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    user_id: str | None = None
    status: str | None = None
    count: int | None = None
    desc: str | None = None
    type: str | None = None
    start_at: int | None = None
    end_at: int | None = None
    keywords: str | None = None
    emails: str | None = None


class Items(MatterMostApiType):
    id: str | None = None
    """The unique ID for the node"""
    version: str | None = None
    """The server version the node is on"""
    schema_version: str | None = None
    """The number of the latest DB migration successfully executed for the node"""
    config_hash: str | None = None
    """The hash of the configuration file the node is using"""
    ipaddress: str | None = None
    """The IP address of the node"""
    hostname: str | None = None
    """The hostname for this node"""


class ClusterInfo1(MatterMostApiType):
    items: Items | None = None


class ClusterInfo(MatterMostApiType):
    __root__: list | ClusterInfo1


class AppError(MatterMostApiType):
    status_code: int | None = None
    id: str | None = None
    message: str | None = None
    request_id: str | None = None


class Status(MatterMostApiType):
    user_id: str | None = None
    status: str | None = None
    manual: bool | None = None
    last_activity_at: int | None = None


class OAuthApp(MatterMostApiType):
    id: str | None = None
    """The client id of the application"""
    client_secret: str | None = None
    """The client secret of the application"""
    name: str | None = None
    """The name of the client application"""
    description: str | None = None
    """A short description of the application"""
    icon_url: str | None = None
    """A URL to an icon to display with the application"""
    callback_urls: list[str] | None = None
    """A list of callback URLs for the appliation"""
    homepage: str | None = None
    """A link to the website of the application"""
    is_trusted: bool | None = None
    """Set this to `true` to skip asking users for permission"""
    create_at: int | None = None
    """The time of registration for the application"""
    update_at: int | None = None
    """The last time of update for the application"""


class Job(MatterMostApiType):
    id: str | None = None
    """The unique id of the job"""
    type: str | None = None
    """The type of job"""
    create_at: int | None = None
    """The time at which the job was created"""
    start_at: int | None = None
    """The time at which the job was started"""
    last_activity_at: int | None = None
    """The last time at which the job had activity"""
    status: str | None = None
    """The status of the job"""
    progress: int | None = None
    """The progress (as a percentage) of the job"""
    data: dict[str, Any] | None = None
    """A freeform data field containing additional information about the job"""


class UserAccessToken(MatterMostApiType):
    id: str | None = None
    """Unique identifier for the token"""
    token: str | None = None
    """The token used for authentication"""
    user_id: str | None = None
    """The user the token authenticates for"""
    description: str | None = None
    """A description of the token usage"""


class UserAccessTokenSanitized(MatterMostApiType):
    id: str | None = None
    """Unique identifier for the token"""
    user_id: str | None = None
    """The user the token authenticates for"""
    description: str | None = None
    """A description of the token usage"""
    is_active: bool | None = None
    """Indicates whether the token is active"""


class GlobalDataRetentionPolicy(MatterMostApiType):
    message_deletion_enabled: bool | None = None
    """Indicates whether data retention policy deletion of messages is enabled globally."""
    file_deletion_enabled: bool | None = None
    """Indicates whether data retention policy deletion of file attachments is enabled globally."""
    message_retention_cutoff: int | None = None
    """The current server timestamp before which messages should be deleted."""
    file_retention_cutoff: int | None = None
    """The current server timestamp before which files should be deleted."""


class DataRetentionPolicyWithoutId(MatterMostApiType):
    display_name: str | None = None
    """The display name for this retention policy."""
    post_duration: int | None = None
    """The number of days a message will be retained before being deleted by this policy.
    If this value is less than 0, the policy has infinite retention (i.e. messages are never deleted)."""


class DataRetentionPolicy(DataRetentionPolicyWithoutId):
    id: str | None = None
    """The ID of this retention policy."""


class DataRetentionPolicyWithTeamAndChannelCounts(DataRetentionPolicy):
    team_count: int | None = None
    """The number of teams to which this policy is applied."""
    channel_count: int | None = None
    """The number of channels to which this policy is applied."""


class DataRetentionPolicyWithTeamAndChannelIds(DataRetentionPolicyWithoutId):
    team_ids: list[str] | None = None
    """The IDs of the teams to which this policy should be applied."""
    channel_ids: list[str] | None = None
    """The IDs of the channels to which this policy should be applied."""


class DataRetentionPolicyCreate(DataRetentionPolicyWithTeamAndChannelIds):
    display_name: str
    """The display name for this retention policy."""
    post_duration: int
    """The number of days a message will be retained before being deleted by this policy.
    If this value is less than 0, the policy has infinite retention (i.e. messages are never deleted)."""


class DataRetentionPolicyForTeam(MatterMostApiType):
    team_id: str | None = None
    """The team ID."""
    post_duration: int | None = None
    """The number of days a message will be retained before being deleted by this policy."""


class RetentionPolicyForTeamList(MatterMostApiType):
    policies: list[DataRetentionPolicyForTeam] | None = None
    """The list of team policies."""
    total_count: int | None = None
    """The total number of team policies."""


class DataRetentionPolicyForChannel(MatterMostApiType):
    channel_id: str | None = None
    """The channel ID."""
    post_duration: int | None = None
    """The number of days a message will be retained before being deleted by this policy."""


class RetentionPolicyForChannelList(MatterMostApiType):
    policies: list[DataRetentionPolicyForChannel] | None = None
    """The list of channel policies."""
    total_count: int | None = None
    """The total number of channel policies."""


class UserNotifyProps(MatterMostApiType):
    email: str | None = None
    """Set to "true" to enable email notifications, "false" to disable. Defaults to "true"."""
    push: str | None = None
    """Set to "all" to receive push notifications for all activity,
    "mention" for mentions and direct messages only, and "none" to disable. Defaults to "mention"."""
    desktop: str | None = None
    """Set to "all" to receive desktop notifications for all activity,
    "mention" for mentions and direct messages only, and "none" to disable. Defaults to "all"."""
    desktop_sound: str | None = None
    """Set to "true" to enable sound on desktop notifications, "false" to disable. Defaults to "true"."""
    mention_keys: str | None = None
    """A comma-separated list of words to count as mentions. Defaults to username and @username."""
    channel: str | None = None
    """Set to "true" to enable channel-wide notifications (@channel, @all, etc.),
    "false" to disable. Defaults to "true"."""
    first_name: str | None = None
    """Set to "true" to enable mentions for first name. Defaults to "true" if a first name is set,
    "false" otherwise."""


class Timezone(MatterMostApiType):
    useAutomaticTimezone: bool | None = None
    """Set to "true" to use the browser/system timezone, "false" to set manually. Defaults to "true"."""
    manualTimezone: str | None = None
    """Value when setting manually the timezone, i.e. "Europe/Berlin"."""
    automaticTimezone: str | None = None
    """This value is set automatically when the "useAutomaticTimezone" is set to "true"."""


class ChannelNotifyProps(MatterMostApiType):
    email: str | None = None
    """Set to "true" to enable email notifications, "false" to disable,
    or "default" to use the global user notification setting."""
    push: str | None = None
    """Set to "all" to receive push notifications for all activity,
    "mention" for mentions and direct messages only,
    "none" to disable, or "default" to use the global user notification setting."""
    desktop: str | None = None
    """Set to "all" to receive desktop notifications for all activity,
    "mention" for mentions and direct messages only,
    "none" to disable, or "default" to use the global user notification setting."""
    mark_unread: str | None = None
    """Set to "all" to mark the channel unread for any new message,
    "mention" to mark unread for new mentions only. Defaults to "all"."""


class Backend(MatterMostApiType):
    executable: str | None = None
    """Path to the executable binary."""


class Executables(MatterMostApiType):
    linux_amd64: str | None = Field(None, alias="""linux-amd64""")
    darwin_amd64: str | None = Field(None, alias="""darwin-amd64""")
    windows_amd64: str | None = Field(None, alias="""windows-amd64""")


class Server(MatterMostApiType):
    executables: Executables | None = None
    """Paths to executable binaries, specifying multiple entry points for different platforms
    when bundled together in a single plugin."""
    executable: str | None = None
    """Path to the executable binary."""


class Webapp(MatterMostApiType):
    bundle_path: str | None = None
    """Path to the webapp JavaScript bundle."""


class PluginManifest(MatterMostApiType):
    id: str | None = None
    """Globally unique identifier that represents the plugin."""
    name: str | None = None
    """Name of the plugin."""
    description: str | None = None
    """Description of what the plugin is and does."""
    version: str | None = None
    """Version number of the plugin."""
    min_server_version: str | None = None
    """The minimum Mattermost server version required for the plugin. Available as server version 5.6."""
    backend: Backend | None = Field(None, deprecated=True)
    """Deprecated in Mattermost 5.2 release."""
    server: Server | None = None
    webapp: Webapp | None = None
    settings_schema: dict[str, Any] | None = None
    """Settings schema used to define the System Console UI for the plugin."""


class MarketplacePlugin(MatterMostApiType):
    homepage_url: str | None = None
    """URL that leads to the homepage of the plugin."""
    icon_data: str | None = None
    """Base64 encoding of a plugin icon SVG."""
    download_url: str | None = None
    """URL to download the plugin."""
    release_notes_url: str | None = None
    """URL that leads to the release notes of the plugin."""
    labels: list[str] | None = None
    """A list of the plugin labels."""
    signature: str | None = None
    """Base64 encoded signature of the plugin."""
    manifest: PluginManifest | None = None
    installed_version: str | None = None
    """Version number of the already installed plugin, if any."""


class PushNotification(MatterMostApiType):
    ack_id: str | None = None
    platform: str | None = None
    server_id: str | None = None
    device_id: str | None = None
    post_id: str | None = None
    category: str | None = None
    sound: str | None = None
    message: str | None = None
    badge: float | None = None
    cont_ava: float | None = None
    team_id: str | None = None
    channel_id: str | None = None
    root_id: str | None = None
    channel_name: str | None = None
    type: str | None = None
    sender_id: str | None = None
    sender_name: str | None = None
    override_username: str | None = None
    override_icon_url: str | None = None
    from_webhook: str | None = None
    version: str | None = None
    is_id_loaded: bool | None = None


class PluginStatus(MatterMostApiType):
    plugin_id: str | None = None
    """Globally unique identifier that represents the plugin."""
    name: str | None = None
    """Name of the plugin."""
    description: str | None = None
    """Description of what the plugin is and does."""
    version: str | None = None
    """Version number of the plugin."""
    cluster_id: str | None = None
    """ID of the cluster in which plugin is running"""
    plugin_path: str | None = None
    """Path to the plugin on the server"""
    state: Literal[
               'NotRunning',
               'Starting',
               'Running',
               'FailedToStart',
               'FailedToStayRunning',
               'Stopping',
           ] | None = None
    """State of the plugin"""


class PluginManifestWebapp(MatterMostApiType):
    id: str | None = None
    """Globally unique identifier that represents the plugin."""
    version: str | None = None
    """Version number of the plugin."""
    webapp: Webapp | None = None


class Role(MatterMostApiType):
    id: str | None = None
    """The unique identifier of the role."""
    name: str | None = None
    """The unique name of the role, used when assigning roles to users/groups in contexts."""
    display_name: str | None = None
    """The human readable name for the role."""
    description: str | None = None
    """A human readable description of the role."""
    permissions: list[str] | None = None
    """A list of the unique names of the permissions this role grants."""
    scheme_managed: bool | None = None
    """indicates if this role is managed by a scheme (true), or is a custom stand-alone role (false)."""


class Scheme(MatterMostApiType):
    id: str | None = None
    """The unique identifier of the scheme."""
    name: str | None = None
    """The human readable name for the scheme."""
    description: str | None = None
    """A human readable description of the scheme."""
    create_at: int | None = None
    """The time at which the scheme was created."""
    update_at: int | None = None
    """The time at which the scheme was last updated."""
    delete_at: int | None = None
    """The time at which the scheme was deleted."""
    scope: str | None = None
    """The scope to which this scheme can be applied, either "team" or "channel"."""
    default_team_admin_role: str | None = None
    """The id of the default team admin role for this scheme."""
    default_team_user_role: str | None = None
    """The id of the default team user role for this scheme."""
    default_channel_admin_role: str | None = None
    """The id of the default channel admin role for this scheme."""
    default_channel_user_role: str | None = None
    """The id of the default channel user role for this scheme."""


class TermsOfService(MatterMostApiType):
    id: str | None = None
    """The unique identifier of the terms of service."""
    create_at: int | None = None
    """The time at which the terms of service was created."""
    user_id: str | None = None
    """The unique identifier of the user who created these terms of service."""
    text: str | None = None
    """The text of terms of service. Supports Markdown."""


class UserTermsOfService(MatterMostApiType):
    user_id: str | None = None
    """The unique identifier of the user who performed this terms of service action."""
    terms_of_service_id: str | None = None
    """The unique identifier of the terms of service the action was performed on."""
    create_at: int | None = None
    """The time in milliseconds that this action was performed."""


class PostIdToReactionsMap(MatterMostApiType):
    __root__: dict[str, list[Reaction]] | None = None


class AddOn(MatterMostApiType):
    id: str | None = None
    name: str | None = None
    display_name: str | None = None
    price_per_seat: str | None = None


class BoardsLimits(MatterMostApiType):
    cards: int | None = None
    views: int | None = None


class FilesLimits(MatterMostApiType):
    total_storage: int | None = None


class IntegrationsLimits(MatterMostApiType):
    enabled: int | None = None


class MessagesLimits(MatterMostApiType):
    history: int | None = None


class TeamsLimits(MatterMostApiType):
    active: int | None = None


class PaymentSetupIntent(MatterMostApiType):
    id: str | None = None
    client_secret: str | None = None


class PaymentMethod(MatterMostApiType):
    type: str | None = None
    last_four: int | None = None
    exp_month: int | None = None
    exp_year: int | None = None
    card_brand: str | None = None
    name: str | None = None


class Address(MatterMostApiType):
    city: str | None = None
    country: str | None = None
    line1: str | None = None
    line2: str | None = None
    postal_code: str | None = None
    state: str | None = None


class CloudCustomer(MatterMostApiType):
    id: str | None = None
    creator_id: str | None = None
    create_at: int | None = None
    email: str | None = None
    name: str | None = None
    num_employees: str | None = None
    contact_first_name: str | None = None
    contact_last_name: str | None = None
    billing_address: Address | None = None
    company_address: Address | None = None
    payment_method: PaymentMethod | None = None


class Subscription(MatterMostApiType):
    id: str | None = None
    customer_id: str | None = None
    product_id: str | None = None
    add_ons: list[str] | None = None
    start_at: int | None = None
    end_at: int | None = None
    create_at: int | None = None
    seats: int | None = None
    dns: str | None = None


class SubscriptionStats(MatterMostApiType):
    remaining_seats: int | None = None
    is_paid_tier: str | None = None


class InvoiceLineItem(MatterMostApiType):
    price_id: str | None = None
    total: int | None = None
    quantity: int | None = None
    price_per_unit: int | None = None
    description: str | None = None
    metadata: list[str] | None = None


class Group(MatterMostApiType):
    id: str | None = None
    name: str | None = None
    display_name: str | None = None
    description: str | None = None
    source: str | None = None
    remote_id: str | None = None
    create_at: int | None = None
    update_at: int | None = None
    delete_at: int | None = None
    has_syncables: bool | None = None


class GroupMember(MatterMostApiType):
    group_id: str | None = None
    user_id: str | None = None
    create_at: int | None = None
    delete_at: int | None = None


class GroupSyncableTeam(MatterMostApiType):
    team_id: str | None = None
    group_id: str | None = None
    auto_add: bool | None = None
    create_at: int | None = None
    delete_at: int | None = None
    update_at: int | None = None


class GroupSyncableChannel(MatterMostApiType):
    channel_id: str | None = None
    group_id: str | None = None
    auto_add: bool | None = None
    create_at: int | None = None
    delete_at: int | None = None
    update_at: int | None = None


class GroupSyncableTeams(MatterMostApiType):
    team_id: str | None = None
    team_display_name: str | None = None
    team_type: str | None = None
    group_id: str | None = None
    auto_add: bool | None = None
    create_at: int | None = None
    delete_at: int | None = None
    update_at: int | None = None


class GroupSyncableChannels(MatterMostApiType):
    channel_id: str | None = None
    channel_display_name: str | None = None
    channel_type: str | None = None
    team_id: str | None = None
    team_display_name: str | None = None
    team_type: str | None = None
    group_id: str | None = None
    auto_add: bool | None = None
    create_at: int | None = None
    delete_at: int | None = None
    update_at: int | None = None


class ChannelModeratedRole(MatterMostApiType):
    value: bool | None = None
    enabled: bool | None = None


class ChannelModeratedRolesPatch(MatterMostApiType):
    guests: bool | None = None
    members: bool | None = None


class ChannelModerationPatch(MatterMostApiType):
    name: str | None = None
    roles: ChannelModeratedRolesPatch | None = None


class ChannelMemberCountByGroup(MatterMostApiType):
    group_id: str | None = None
    """ID of the group"""
    channel_member_count: float | None = None
    """Total number of group members in the channel"""
    channel_member_timezones_count: float | None = None
    """Total number of unique timezones for the group members in the channel"""


class LDAPGroup(MatterMostApiType):
    has_syncables: bool | None = None
    mattermost_group_id: str | None = None
    primary_key: str | None = None
    name: str | None = None


CategoryType = Literal['channels', 'custom', 'direct_messages', 'favorites']


class SidebarCategory(MatterMostApiType):
    id: str | None = None
    user_id: str | None = None
    team_id: str | None = None
    display_name: str | None = None
    type: CategoryType | None = None


class SidebarCategoryWithChannels(MatterMostApiType):
    id: str | None = None
    user_id: str | None = None
    team_id: str | None = None
    display_name: str | None = None
    type: CategoryType | None = None
    channel_ids: list[str] | None = None


class OrderedSidebarCategories(MatterMostApiType):
    order: list[str] | None = None
    categories: list[SidebarCategoryWithChannels] | None = None


class Bot(MatterMostApiType):
    user_id: str | None = None
    """The user id of the associated user entry."""
    create_at: int | None = None
    """The time in milliseconds a bot was created"""
    update_at: int | None = None
    """The time in milliseconds a bot was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a bot was deleted"""
    username: str | None = None
    display_name: str | None = None
    description: str | None = None
    owner_id: str | None = None
    """The user id of the user that currently owns this bot."""


class ServerBusy(MatterMostApiType):
    busy: bool | None = None
    """True if the server is marked as busy (under high load)"""
    expires: int | None = None
    """timestamp - number of seconds since Jan 1, 1970 UTC."""


class GroupWithSchemeAdmin(MatterMostApiType):
    group: Group | None = None
    scheme_admin: bool | None = None


class GroupsAssociatedToChannels(MatterMostApiType):
    __root__: dict[str, list[GroupWithSchemeAdmin]] | None = None


class OrphanedRecord(MatterMostApiType):
    parent_id: str | None = None
    """the id of the parent relation (table) entry."""
    child_id: str | None = None
    """the id of the child relation (table) entry."""


class RelationalIntegrityCheckData(MatterMostApiType):
    parent_name: str | None = None
    """the name of the parent relation (table)."""
    child_name: str | None = None
    """the name of the child relation (table)."""
    parent_id_attr: str | None = None
    """the name of the attribute (column) containing the parent id."""
    child_id_attr: str | None = None
    """the name of the attribute (column) containing the child id."""
    records: list[OrphanedRecord] | None = None
    """the list of orphaned records found."""


class IntegrityCheckResult(MatterMostApiType):
    data: RelationalIntegrityCheckData | None = None
    err: str | None = None
    """a string value set in case of error."""


class UploadSession(MatterMostApiType):
    id: str | None = None
    """The unique identifier for the upload."""
    type: Literal['attachment', 'import'] | None = None
    """The type of the upload."""
    create_at: int | None = None
    """The time the upload was created in milliseconds."""
    user_id: str | None = None
    """The ID of the user performing the upload."""
    channel_id: str | None = None
    """The ID of the channel to upload to."""
    filename: str | None = None
    """The name of the file to upload."""
    file_size: int | None = None
    """The size of the file to upload in bytes."""
    file_offset: int | None = None
    """The amount of data uploaded in bytes."""


class Notice(MatterMostApiType):
    id: str | None = None
    """Notice ID"""
    sysAdminOnly: bool | None = None
    """Does this notice apply only to sysadmins"""
    teamAdminOnly: bool | None = None
    """Does this notice apply only to team admins"""
    action: str | None = None
    """Optional action to perform on action button click. (defaults to closing the notice)"""
    actionParam: str | None = None
    """Optional action parameter. Example: {"action": "url", actionParam: "/console/some-page"}"""
    actionText: str | None = None
    """Optional override for the action button text (defaults to OK)"""
    description: str | None = None
    """Notice content. Use {{Mattermost}} instead of plain text to support white-labeling. Text supports Markdown."""
    image: str | None = None
    """URL of image to display"""
    title: str | None = None
    """Notice title. Use {{Mattermost}} instead of plain text to support white-labeling. Text supports Markdown."""


class SharedChannel(MatterMostApiType):
    id: str | None = None
    """Channel id of the shared channel"""
    team_id: str | None = None
    home: bool | None = None
    """Is this the home cluster for the shared channel"""
    readonly: bool | None = None
    """Is this shared channel shared as read only"""
    name: str | None = None
    """Channel name as it is shared (may be different than original channel name)"""
    display_name: str | None = None
    """Channel display name as it appears locally"""
    purpose: str | None = None
    header: str | None = None
    creator_id: str | None = None
    """Id of the user that shared the channel"""
    create_at: int | None = None
    """Time in milliseconds that the channel was shared"""
    update_at: int | None = None
    """Time in milliseconds that the shared channel record was last updated"""
    remote_id: str | None = None
    """Id of the remote cluster where the shared channel is homed"""


class RemoteCluster(MatterMostApiType):
    remote_id: str | None = None
    remote_team_id: str | None = None
    name: str | None = None
    display_name: str | None = None
    site_url: str | None = None
    """URL of the remote cluster"""
    default_team_id: str | None = None
    """The team where channels from invites are created"""
    create_at: int | None = None
    """Time in milliseconds that the remote cluster was created"""
    delete_at: int | None = None
    """Time in milliseconds that the remote cluster record was deleted"""
    last_ping_at: int | None = None
    """Time in milliseconds when the last ping to the remote cluster was run"""
    token: str | None = None
    remote_token: str | None = None
    topics: str | None = None
    creator_id: str | None = None
    plugin_id: str | None = None
    options: int | None = None
    """A bitmask with a set of option flags"""


class RemoteClusterInfo(MatterMostApiType):
    display_name: str | None = None
    """The display name for the remote cluster"""
    create_at: int | None = None
    """The time in milliseconds a remote cluster was created"""
    last_ping_at: int | None = None
    """The time in milliseconds a remote cluster was last pinged successfully"""


class SharedChannelRemote(MatterMostApiType):
    id: str | None = None
    """The id of the shared channel remote"""
    channel_id: str | None = None
    """The id of the channel"""
    creator_id: str | None = None
    """Id of the user that invited the remote to share the channel"""
    create_at: int | None = None
    """Time in milliseconds that the remote was invited to the channel"""
    update_at: int | None = None
    """Time in milliseconds that the shared channel remote record was last updated"""
    delete_at: int | None = None
    """Time in milliseconds that the shared chanenl remote record was deleted"""
    is_invite_accepted: bool | None = None
    """Indicates if the invite has been accepted by the remote"""
    is_invite_confirmed: bool | None = None
    """Indicates if the invite has been confirmed by the remote"""
    remote_id: str | None = None
    """Id of the remote cluster that the channel is shared with"""
    last_post_update_at: int | None = None
    """Time in milliseconds of the last post in the channel that was synchronized with the remote update_at"""
    last_post_id: str | None = None
    """Id of the last post in the channel that was synchronized with the remote"""
    last_post_create_at: str | None = None
    """Time in milliseconds of the last post in the channel that was synchronized with the remote create_at"""
    last_post_create_id: str | None = None


class SystemStatusResponse(MatterMostApiType):
    AndroidLatestVersion: str | None = None
    """Latest Android version supported"""
    AndroidMinVersion: str | None = None
    """Minimum Android version supported"""
    DesktopLatestVersion: str | None = None
    """Latest desktop version supported"""
    DesktopMinVersion: str | None = None
    """Minimum desktop version supported"""
    IosLatestVersion: str | None = None
    """Latest iOS version supported"""
    IosMinVersion: str | None = None
    """Minimum iOS version supported"""
    database_status: str | None = None
    """Status of database ("OK" or "UNHEALTHY"). Included when get_server_status parameter set."""
    filestore_status: str | None = None
    """Status of filestore ("OK" or "UNHEALTHY"). Included when get_server_status parameter set."""
    status: str | None = None
    """Status of server ("OK" or "UNHEALTHY"). Included when get_server_status parameter set."""
    CanReceiveNotifications: str | None = None
    """Whether the device id provided can receive notifications ("true", "false" or "unknown").
    Included when device_id parameter set."""


class LicenseRenewalLink(MatterMostApiType):
    renewal_link: str | None = None
    """License renewal link"""


class System(MatterMostApiType):
    name: str | None = None
    """System property name"""
    value: str | None = None
    """System property value"""


class PostsUsage(MatterMostApiType):
    count: float | None = None
    """Total no. of posts"""


class StorageUsage(MatterMostApiType):
    bytes: float | None = None
    """Total file storage usage for the instance in bytes rounded down to the most significant digit"""


class PostAcknowledgement(MatterMostApiType):
    user_id: str | None = None
    """The ID of the user that made this acknowledgement."""
    post_id: str | None = None
    """The ID of the post to which this acknowledgement was made."""
    acknowledged_at: int | None = None
    """The time in milliseconds in which this acknowledgement was made."""


class AllowedIPRange(MatterMostApiType):
    CIDRBlock: str | None = None
    """An IP address range in CIDR notation"""
    Description: str | None = None
    """A description for the CIDRBlock"""


class UserReport(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a user was created"""
    update_at: int | None = None
    """The time in milliseconds a user was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a user was deleted"""
    username: str | None = None
    auth_data: str | None = None
    auth_service: str | None = None
    email: str | None = None
    nickname: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    position: str | None = None
    roles: str | None = None
    locale: str | None = None
    timezone: Timezone | None = None
    disable_welcome_email: bool | None = None
    last_login: int | None = None
    """Last time the user was logged in"""
    last_status_at: int | None = None
    """Last time the user's status was updated"""
    last_post_date: int | None = None
    """Last time the user made a post within the given date range"""
    days_active: int | None = None
    """Total number of days a user posted within the given date range"""
    total_posts: int | None = None
    """Total number of posts made by a user within the given date range"""


class Installation(MatterMostApiType):
    id: str | None = None
    """A unique identifier"""
    allowed_ip_ranges: AllowedIPRange | None = None
    state: str | None = None
    """The current state of the installation"""


class ServerLimits(MatterMostApiType):
    maxUsersLimit: int | None = None
    """The maximum number of users allowed on server"""
    activeUserCount: int | None = None
    """The number of active users in the server"""


class OutgoingOAuthConnectionGetItem(MatterMostApiType):
    id: str | None = None
    """The unique identifier for the outgoing OAuth connection."""
    name: str | None = None
    """The name of the outgoing OAuth connection."""
    create_at: int | None = None
    """The time in milliseconds the outgoing OAuth connection was created."""
    update_at: int | None = None
    """The time in milliseconds the outgoing OAuth connection was last updated."""
    grant_type: str | None = None
    """The grant type of the outgoing OAuth connection."""
    audiences: str | None = None
    """The audiences of the outgoing OAuth connection."""


class OutgoingOAuthConnectionPostItem(MatterMostApiType):
    name: str | None = None
    """The name of the outgoing OAuth connection."""
    client_id: str | None = None
    """The client ID of the outgoing OAuth connection."""
    client_secret: str | None = None
    """The client secret of the outgoing OAuth connection."""
    credentials_username: str | None = None
    """The username of the credentials of the outgoing OAuth connection."""
    credentials_password: str | None = None
    """The password of the credentials of the outgoing OAuth connection."""
    oauth_token_url: str | None = None
    """The OAuth token URL of the outgoing OAuth connection."""
    grant_type: str | None = None
    """The grant type of the outgoing OAuth connection."""
    audiences: str | None = None
    """The audiences of the outgoing OAuth connection."""


class FieldModel(MatterMostApiType):
    name: str | None = None
    """The name of the field."""
    description: str | None = None
    """A description of the field."""


class AccessControlFieldsAutocompleteResponse(MatterMostApiType):
    fields: list[FieldModel] | None = None


class AccessControlPolicy(MatterMostApiType):
    id: str | None = None
    """The unique identifier of the policy."""
    name: str | None = None
    """The unique name for the policy."""
    display_name: str | None = None
    """The human-readable name for the policy."""
    description: str | None = None
    """A description of the policy."""
    expression: str | None = None
    """The CEL expression defining the policy rules."""
    is_active: bool | None = None
    """Whether the policy is currently active and enforced."""
    create_at: int | None = None
    """The time in milliseconds the policy was created."""
    update_at: int | None = None
    """The time in milliseconds the policy was last updated."""
    delete_at: int | None = None
    """The time in milliseconds the policy was deleted."""


class AccessControlPolicySearch(MatterMostApiType):
    term: str | None = None
    """The search term to match against policy names or display names."""
    is_active: bool | None = None
    """Filter policies by active status."""
    page: int | None = None
    """The page number to return."""
    per_page: int | None = None
    """The number of policies to return per page."""


class ChannelSearch(MatterMostApiType):
    term: str | None = None
    """The string to search in the channel name, display name, and purpose."""
    team_ids: list[str] | None = None
    """Filters results to channels belonging to the given team ids."""
    public: bool | None = None
    """Filters results to only return Public / Open channels."""
    private: bool | None = None
    """Filters results to only return Private channels."""
    deleted: bool | None = None
    """Filters results to only return deleted / archived channels."""
    include_deleted: bool | None = None
    """Whether to include deleted channels in the search results."""


class ChannelsWithCount(MatterMostApiType):
    channels: ChannelListWithTeamData | None = None
    total_count: int | None = None
    """The total number of channels."""


class ExpressionError(MatterMostApiType):
    message: str | None = None
    """The error message."""
    field: str | None = None
    """The field related to the error, if applicable."""
    line: int | None = None
    """The line number where the error occurred in the expression."""
    column: int | None = None
    """The column number where the error occurred in the expression."""


class QueryExpressionParams(MatterMostApiType):
    expression: str | None = None
    """The policy expression to test."""
    term: str | None = None
    """A search term to filter users against whom the expression is tested."""
    limit: int | None = None
    """The maximum number of users to return."""
    after: str | None = None
    """The ID of the user to start the test after (for pagination)."""


class CELExpression(MatterMostApiType):
    expression: str | None = None
    """The CEL expression to visualize."""


class Condition(MatterMostApiType):
    attribute: str | None = None
    """The attribute name."""
    operator: str | None = None
    """The operator of a single condition."""
    value: str | None = None
    """The value."""
    value_type: str | None = None
    """The value type."""


class PlaybookRunMetadata(MatterMostApiType):
    channel_name: str | None = Field(None, examples=['server-down-in-eu-cluster'])
    """Name of the channel associated to the playbook run."""
    channel_display_name: str | None = Field(None, examples=['Server down in EU cluster'])
    """Display name of the channel associated to the playbook run."""
    team_name: str | None = Field(None, examples=['sre-staff'])
    """Name of the team the playbook run is in."""
    num_members: int | None = Field(None, examples=[25])
    """Number of users that have been members of the playbook run at any point."""
    total_posts: int | None = Field(None, examples=[202])
    """Number of posts in the channel associated to the playbook run."""


class PlaybookAutofollows(MatterMostApiType):
    total_count: int | None = Field(None, examples=[12])
    """The total number of users who marked this playbook to auto-follow runs."""
    items: list[str] | None = None
    """The user IDs of who marked this playbook to auto-follow."""


class OwnerInfo(MatterMostApiType):

    user_id: str = Field(..., examples=['ahz0s61gh275i7z2ag4g1ntvjm'])
    """A unique, 26 characters long, alphanumeric identifier for the owner."""
    username: str = Field(..., examples=['aaron.medina'])
    """Owner's username."""


class TriggerIdReturn(MatterMostApiType):
    trigger_id: str = Field(..., examples=['ceenjwsg6tgdzjpofxqemy1aio'])
    """The trigger_id returned by the slash command."""


class ChecklistItem(MatterMostApiType):
    id: str | None = Field(None, examples=['6f6nsgxzoq84fqh1dnlyivgafd'])
    """A unique, 26 characters long, alphanumeric identifier for the checklist item."""
    title: str | None = Field(None, examples=['Gather information from customer.'])
    """The title of the checklist item."""
    state: Literal['', 'in_progress', 'closed'] | None = Field(None, examples=['closed'])
    """The state of the checklist item. An empty string means that the item is not done."""
    state_modified: int | None = Field(None, examples=[1607774621321])
    """The timestamp for the latest modification of the item's state,
    formatted as the number of milliseconds since the Unix epoch. It equals 0 if the item was never modified."""
    assignee_id: str | None = Field(None, examples=['pisdatkjtdlkdhht2v4inxuzx1'])
    """The identifier of the user that has been assigned to complete this item.
    If the item has no assignee, this is an empty string."""
    assignee_modified: int | None = Field(None, examples=[1608897821125])
    """The timestamp for the latest modification of the item's assignee,
    formatted as the number of milliseconds since the Unix epoch. It equals 0 if the item never got an assignee."""
    command: str | None = Field(None, examples=['/opsgenie on-call'])
    """The slash command associated with this item. If the item has no slash command associated,
    this is an empty string"""
    command_last_run: int | None = Field(None, examples=[1608552221019])
    """The timestamp for the latest execution of the item's command,
    formatted as the number of milliseconds since the Unix epoch. It equals 0 if the command was never executed."""
    description: str | None = Field(
        None,
        examples=['Ask the customer for more information in [Zendesk](https://www.zendesk.com/).'],
    )
    """A detailed description of the checklist item, formatted with Markdown."""


class Error(MatterMostApiType):
    error: str = Field(..., examples=['Error retrieving the resource.'])
    """A message with the error description."""
    details: str = Field(..., examples=['Specific details about the error, depending on the case.'])
    """Further details on where and why this error happened."""


class User(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a user was created"""
    update_at: int | None = None
    """The time in milliseconds a user was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a user was deleted"""
    username: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    nickname: str | None = None
    email: str | None = None
    email_verified: bool | None = None
    auth_service: str | None = None
    roles: str | None = None
    locale: str | None = None
    notify_props: UserNotifyProps | None = None
    props: dict[str, Any] | None = None
    last_password_update: int | None = None
    last_picture_update: int | None = None
    failed_attempts: int | None = None
    mfa_active: bool | None = None
    timezone: Timezone | None = None
    terms_of_service_id: str | None = None
    """ID of accepted terms of service, if any. This field is not present if empty."""
    terms_of_service_create_at: int | None = None
    """The time in milliseconds the user accepted the terms of service"""


class ChannelMember(MatterMostApiType):
    channel_id: str | None = None
    user_id: str | None = None
    roles: str | None = None
    last_viewed_at: int | None = None
    """The time in milliseconds the channel was last viewed by the user"""
    msg_count: int | None = None
    mention_count: int | None = None
    notify_props: ChannelNotifyProps | None = None
    last_update_at: int | None = None
    """The time in milliseconds the channel member was last updated"""


class ChannelMemberWithTeamData(ChannelMember):
    team_display_name: str | None = None
    """The display name of the team to which this channel belongs."""
    team_name: str | None = None
    """The name of the team to which this channel belongs."""
    team_update_at: int | None = None
    """The time at which the team to which this channel belongs was last updated."""


class ChannelData(MatterMostApiType):
    channel: Channel | None = None
    member: ChannelMember | None = None


class ChannelBookmarkWithFileInfo(ChannelBookmark):
    file: FileInfo | None = None


class UpdateChannelBookmarkResponse(MatterMostApiType):
    updated: ChannelBookmarkWithFileInfo | None = None
    deleted: ChannelBookmarkWithFileInfo | None = None


class FileInfoList(MatterMostApiType):
    order: list[str] | None = Field(None, examples=[['file_info_id1', 'file_info_id2']])
    file_infos: dict[str, FileInfo] | None = None
    next_file_id: str | None = None
    """The ID of next file info. Not omitted when empty or not relevant."""
    prev_file_id: str | None = None
    """The ID of previous file info. Not omitted when empty or not relevant."""


class PostMetadata(MatterMostApiType):
    embeds: list[Embed] | None = None
    """Information about content embedded in the post including OpenGraph previews, image link previews,
    and message attachments. This field will be null if the post does not contain embedded content."""
    emojis: list[Emoji] | None = None
    """The custom emojis that appear in this point or have been used in reactions to this post.
    This field will be null if the post does not contain custom emojis."""
    files: list[FileInfo] | None = None
    """The FileInfo objects for any files attached to the post.
    This field will be null if the post does not have any file attachments."""
    images: list[Image] | Images | None = None
    """An object mapping the URL of an external image to an object containing the dimensions of that image.
    This field will be null if the post or its embedded content does not reference any external images."""
    reactions: list[Reaction] | None = None
    """Any reactions made to this point. This field will be null if no reactions have been made to this post."""
    priority: Priority | None = None
    """Post priority set for this post. This field will be null if no priority metadata has been set."""
    acknowledgements: list[PostAcknowledgement] | None = None
    """Any acknowledgements made to this point."""


class UserAutocomplete(MatterMostApiType):
    users: list[User] | None = None
    """A list of users that are the main result of the query"""
    out_of_channel: list[User] | None = None
    """A special case list of users returned when autocompleting in a specific channel.
     Omitted when empty or not relevant"""


class UserAutocompleteInTeam(MatterMostApiType):
    in_team: list[User] | None = None
    """A list of user objects in the team"""


class UserAutocompleteInChannel(MatterMostApiType):
    in_channel: list[User] | None = None
    """A list of user objects in the channel"""
    out_of_channel: list[User] | None = None
    """A list of user objects not in the channel"""


class SlackAttachment(MatterMostApiType):
    Id: str | None = None
    Fallback: str | None = None
    Color: str | None = None
    Pretext: str | None = None
    AuthorName: str | None = None
    AuthorLink: str | None = None
    AuthorIcon: str | None = None
    Title: str | None = None
    TitleLink: str | None = None
    Text: str | None = None
    Fields: list[SlackAttachmentField] | None = None
    ImageURL: str | None = None
    ThumbURL: str | None = None
    Footer: str | None = None
    FooterIcon: str | None = None
    Timestamp: str | None = None
    """The timestamp of the slack attachment, either type of string or integer"""


class Product(MatterMostApiType):
    id: str | None = None
    name: str | None = None
    description: str | None = None
    price_per_seat: str | None = None
    add_ons: list[AddOn] | None = None


class ProductLimits(MatterMostApiType):
    boards: BoardsLimits | None = None
    files: FilesLimits | None = None
    integrations: IntegrationsLimits | None = None
    messages: MessagesLimits | None = None
    teams: TeamsLimits | None = None


class Invoice(MatterMostApiType):
    id: str | None = None
    number: str | None = None
    create_at: int | None = None
    total: int | None = None
    tax: int | None = None
    status: str | None = None
    period_start: int | None = None
    period_end: int | None = None
    subscription_id: str | None = None
    item: list[InvoiceLineItem] | None = None


class ChannelModeratedRoles(MatterMostApiType):
    guests: ChannelModeratedRole | None = None
    members: ChannelModeratedRole | None = None


class LDAPGroupsPaged(MatterMostApiType):
    count: float | None = None
    """Total number of groups"""
    groups: list[LDAPGroup] | None = None


class ScheduledPost(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a scheduled post was created"""
    update_at: int | None = None
    """The time in milliseconds a scheduled post was last updated"""
    user_id: str | None = None
    channel_id: str | None = None
    root_id: str | None = None
    message: str | None = None
    props: dict[str, Any] | None = None
    file_ids: list[str] | None = None
    scheduled_at: int | None = None
    """The time in milliseconds a scheduled post is scheduled to be sent at"""
    processed_at: int | None = None
    """The time in milliseconds a scheduled post was processed at"""
    error_code: str | None = None
    """Explains the error behind why a scheduled post could not have been sent"""
    metadata: PostMetadata | None = None


class AccessControlPoliciesWithCount(MatterMostApiType):
    policies: list[AccessControlPolicy] | None = None
    total_count: int | None = None
    """The total number of policies."""


class AccessControlPolicyTestResponse(MatterMostApiType):
    users: list[User] | None = None
    """A list of users affected by the policy expression."""
    total_count: int | None = None
    """The total number of users affected."""


class VisualExpression(MatterMostApiType):
    conditions: list[Condition] | None = None
    """The visual AST for the CEL expression"""


class Checklist(MatterMostApiType):
    id: str | None = Field(None, examples=['6f6nsgxzoq84fqh1dnlyivgafd'])
    """A unique, 26 characters long, alphanumeric identifier for the checklist."""
    title: str | None = Field(None, examples=['Triage issue'])
    """The title of the checklist."""
    items: list[ChecklistItem] | None = None
    """The list of tasks to do."""


class Post(MatterMostApiType):
    id: str | None = None
    create_at: int | None = None
    """The time in milliseconds a post was created"""
    update_at: int | None = None
    """The time in milliseconds a post was last updated"""
    delete_at: int | None = None
    """The time in milliseconds a post was deleted"""
    edit_at: int | None = None
    user_id: str | None = None
    channel_id: str | None = None
    root_id: str | None = None
    original_id: str | None = None
    message: str | None = None
    type: str | None = None
    props: dict[str, Any] | None = None
    hashtag: str | None = None
    file_ids: list[str] | None = None
    pending_post_id: str | None = None
    metadata: PostMetadata | None = None


class PostList(MatterMostApiType):
    order: list[str] | None = Field(None, examples=[['post_id1', 'post_id12']])
    posts: dict[str, Post] | None = None
    next_post_id: str | None = None
    """The ID of next post. Not omitted when empty or not relevant."""
    prev_post_id: str | None = None
    """The ID of previous post. Not omitted when empty or not relevant."""
    has_next: bool | None = None
    """Whether there are more items after this page."""


class PostListWithSearchMatches(MatterMostApiType):
    order: list[str] | None = Field(None, examples=[['post_id1', 'post_id12']])
    posts: dict[str, Post] | None = None
    matches: dict[str, list[str]] | None = Field(
        None,
        examples=[{'post_id1': ['search match 1', 'search match 2']}],
    )
    """A mapping of post IDs to a list of matched terms within the post.
    This field will only be populated on servers running version 5.1 or greater with Elasticsearch enabled."""


class CommandResponse(MatterMostApiType):
    ResponseType: str | None = None
    """The response type either in_channel or ephemeral"""
    Text: str | None = None
    Username: str | None = None
    IconURL: str | None = None
    GotoLocation: str | None = None
    Attachments: list[SlackAttachment] | None = None


class ChannelModeration(MatterMostApiType):
    name: str | None = None
    roles: ChannelModeratedRoles | None = None


class UserThread(MatterMostApiType):
    id: str | None = None
    """ID of the post that is this thread's root"""
    reply_count: int | None = None
    """number of replies in this thread"""
    last_reply_at: int | None = None
    """timestamp of the last post to this thread"""
    last_viewed_at: int | None = None
    """timestamp of the last time the user viewed this thread"""
    participants: list[Post] | None = None
    """list of users participating in this thread. only includes IDs unless 'extended' was set to 'true'"""
    post: Post | None = None


class UserThreads(MatterMostApiType):
    total: int | None = None
    """Total number of threads (used for paging)"""
    threads: list[UserThread] | None = None
    """Array of threads"""


class PlaybookRun(MatterMostApiType):
    id: str | None = Field(None, examples=['mx3xyzdojfgyfdx8sc8of1gdme'])
    """A unique, 26 characters long, alphanumeric identifier for the playbook run."""
    name: str | None = Field(None, examples=['Server down in EU cluster'])
    """The name of the playbook run."""
    description: str | None = Field(
        None,
        examples=['There is one server in the EU cluster that is not responding since April 12.'],
    )
    """The description of the playbook run."""
    is_active: bool | None = None
    """True if the playbook run is ongoing; false if the playbook run is ended."""
    owner_user_id: str | None = Field(None, examples=['bqnbdf8uc0a8yz4i39qrpgkvtg'])
    """The identifier of the user that is commanding the playbook run."""
    team_id: str | None = Field(None, examples=['61ji2mpflefup3cnuif80r5rde'])
    """The identifier of the team where the playbook run's channel is in."""
    channel_id: str | None = Field(None, examples=['hwrmiyzj3kadcilh3ukfcnsbt6'])
    """The identifier of the playbook run's channel."""
    create_at: int | None = Field(None, examples=[1606807976289])
    """The playbook run creation timestamp, formatted as the number of milliseconds since the Unix epoch."""
    end_at: int | None = None
    """The playbook run finish timestamp, formatted as the number of milliseconds since the Unix epoch.
     It equals 0 if the playbook run is not finished."""
    delete_at: int | None = None
    """The playbook run deletion timestamp, formatted as the number of milliseconds since the Unix epoch.
     It equals 0 if the playbook run is not deleted."""
    active_stage: int | None = Field(None, examples=[1])
    """Zero-based index of the currently active stage."""
    active_stage_title: str | None = Field(None, examples=['Triage issue'])
    """The title of the currently active stage."""
    post_id: str | None = Field(None, examples=['b2ntfcrl4ujivl456ab4b3aago'])
    """If the playbook run was created from a post, this field contains the identifier of such post.
    If not, this field is empty."""
    playbook_id: str | None = Field(None, examples=['0y4a0ntte97cxvfont8y84wa7x'])
    """The identifier of the playbook with from which this playbook run was created."""
    checklists: list[Checklist] | None = None


class PlaybookRunList(MatterMostApiType):
    total_count: int | None = Field(None, examples=[305])
    """The total number of playbook runs in the list, regardless of the paging."""
    page_count: int | None = Field(None, examples=[2])
    """The total number of pages. This depends on the total number
    of playbook runs in the database and the per_page parameter sent with the request."""
    has_more: bool | None = Field(None, examples=[True])
    """A boolean describing whether there are more pages after the currently returned."""
    items: list[PlaybookRun] | None = None
    """The playbook runs in this page."""


class Playbook(MatterMostApiType):
    id: str | None = Field(None, examples=['iz0g457ikesz55dhxcfa0fk9yy'])
    """A unique, 26 characters long, alphanumeric identifier for the playbook."""
    title: str | None = Field(None, examples=['Cloud PlaybookRuns'])
    """The title of the playbook."""
    description: str | None = Field(
        None,
        examples=['A playbook to follow when there is a playbook run regarding the availability of the cloud service.'],
    )
    team_id: str | None = Field(None, examples=['p03rbi6viyztysbqnkvcqyel2i'])
    """The identifier of the team where the playbook is in."""
    create_public_playbook_run: bool | None = Field(None, examples=[True])
    """A boolean indicating whether the playbook runs created from this playbook should be public or private."""
    create_at: int | None = Field(None, examples=[1602235338837])
    """The playbook creation timestamp, formatted as the number of milliseconds since the Unix epoch."""
    delete_at: int | None = None
    """The playbook deletion timestamp, formatted as the number of milliseconds since the Unix epoch.
    It equals 0 if the playbook is not deleted."""
    num_stages: int | None = Field(None, examples=[3])
    """The number of stages defined in this playbook."""
    num_steps: int | None = Field(None, examples=[18])
    """The total number of steps from all the stages defined in this playbook."""
    checklists: list[Checklist] | None = None
    """The stages defined in this playbook."""
    member_ids: list[str] | None = Field(None, examples=['ilh6s1j4yefbdhxhtlzt179i6m'])
    """The identifiers of all the users that are members of this playbook."""


class PlaybookList(MatterMostApiType):
    total_count: int | None = Field(None, examples=[305])
    """The total number of playbooks in the list, regardless of the paging."""
    page_count: int | None = Field(None, examples=[2])
    """The total number of pages. This depends on the total number of playbooks in the database
    and the per_page parameter sent with the request."""
    has_more: bool | None = Field(None, examples=[True])
    """A boolean describing whether there are more pages after the currently returned."""
    items: list[Playbook] | None = None
    """The playbooks in this page."""


class WebhookOnCreationPayload(PlaybookRun):
    channel_url: str | None = Field(None, examples=['https://example.com/ad-1/channels/channel-name'])
    """Absolute URL to the playbook run's channel."""
    details_url: str | None = Field(None, examples=['https://example.com/ad-1/playbooks/runs/playbookRunID'])
    """Absolute URL to the playbook run's details."""


class WebhookOnStatusUpdatePayload(PlaybookRun):
    channel_url: str | None = Field(None, examples=['https://example.com/ad-1/channels/channel-name'])
    """Absolute URL to the playbook run's channel."""
    details_url: str | None = Field(None, examples=['https://example.com/ad-1/playbooks/runs/playbookRunID'])
    """Absolute URL to the playbook run's details."""
